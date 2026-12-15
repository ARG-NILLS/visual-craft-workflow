"""Validación opcional de fichas. No otorga permisos ni ejecuta las acciones que recibe."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT / "workflow.json").read_text(encoding="utf-8-sig"))
READ = {"leer", "proponer"}
LIMIT = 256 * 1024


def require(value, reason):
    if not value:
        raise ValueError(reason)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def strings(data, name):
    items = data.get(name)
    require(isinstance(items, list) and items and all(text(x) for x in items),
            "Revisá la lista " + name)
    return set(items)


def check(data, event):
    require(isinstance(data, dict) and type(data.get("version")) is int and
            data.get("version") == SPEC["version"], "Versión de ficha inválida")
    require(event in SPEC["eventos"], "Evento desconocido")
    route = data.get("ruta")
    require(text(route) and route in SPEC["rutas"], "Recorrido desconocido")
    mode = data.get("modo")
    require(mode in ("auditoria","plan","implementacion"), "Modo inválido")
    require(text(data.get("objetivo")), "Falta el objetivo")
    scope = strings(data, "alcance")
    strings(data, "preservar")
    allowed = strings(data, "autorizado")
    readonly = mode != "implementacion" or route in ("auditoria", "fuera_de_alcance")
    require(allowed <= set(SPEC["acciones"]), "Acción desconocida en la autorización")
    require(not readonly or allowed <= READ, "El alcance es de solo lectura")
    result = {"evento":event, "ruta":route, "solo_lectura":readonly, "estado":"coherente",
              "guias":SPEC["rutas"][route]["guias"]}
    if event == "inicio":
        return 0, result
    actions = data.get("acciones")
    require(isinstance(actions,list) and actions, "Faltan las acciones declaradas")
    for action in actions:
        require(isinstance(action,dict), "Acción inválida")
        kind, target = action.get("tipo"), action.get("destino")
        require(text(kind) and kind in allowed and text(target) and target in scope,
                "Acción o destino fuera del alcance declarado")
        if kind not in READ | {"editar"}:
            require(text(action.get("autorizacion_especifica")) and
                    text(action.get("recuperacion")),
                    "Falta documentar la autorización específica y la recuperación o sus límites")
    if event == "antes_de_actuar":
        return 0, result
    for decision in data.get("decisiones", []):
        require(isinstance(decision, dict) and all(text(decision.get(key)) for key in
                ("eleccion", "motivo", "validar")), "Decisión sin fundamento o prueba prevista")
    controls = data.get("controles")
    require(isinstance(controls,list) and controls, "Faltan comprobaciones")
    states = ("cumple", "falla", "pendiente", "no aplica")
    counts = dict.fromkeys(states,0)
    regressions, missing = [], []
    for number,row in enumerate(controls,1):
        require(isinstance(row,dict) and text(row.get("criterio")), "Falta el criterio")
        status = row.get("estado")
        require(status in states and row.get("antes") in states+(None,), "Estado inválido")
        evidence = "evidencia" if status in ("cumple","falla") else "motivo"
        require(text(row.get(evidence)), f"Control {number} sin {evidence}")
        counts[status] += 1
        if row.get("antes") == "cumple" and status == "falla":
            regressions.append(number)
        if row.get("antes") == "cumple" and status in ("pendiente","no aplica"):
            missing.append(number)
    incomplete = counts["falla"] or counts["pendiente"] or missing or not counts["cumple"]
    if incomplete:
        require(text(data.get("siguiente")), "Falta el siguiente paso para resolver o revisar el pendiente")
        result["estado"] = "parcial"
    result.update(controles=counts, regresiones=regressions, cobertura_perdida=missing)
    return (3 if incomplete else 0), result


def unique(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, "Hay claves JSON repetidas")
        obj[key] = value
    return obj


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("ficha", help="Archivo JSON o - para entrada estándar")
    cli.add_argument("--evento",choices=SPEC["eventos"],required=True)
    args=cli.parse_args()
    try:
        if args.ficha == "-":
            raw=sys.stdin.buffer.read(LIMIT+1)
        else:
            with Path(args.ficha).open("rb") as stream:
                raw=stream.read(LIMIT+1)
        require(len(raw)<=LIMIT, "La ficha supera 256 KiB")
        data=json.loads(raw.decode("utf-8-sig"),object_pairs_hook=unique)
        code,result=check(data,args.evento)
    except (UnicodeError, OSError, json.JSONDecodeError, RecursionError, TypeError):
        code,result=2,{"estado":"invalida","motivo":"No se pudo leer la ficha JSON"}
    except ValueError as error:
        code,result=2,{"estado":"invalida","motivo":str(error)}
    print(json.dumps(result,ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
