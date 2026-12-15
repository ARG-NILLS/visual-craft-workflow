import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import validar_flujo as flow


class Portabilidad(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/"examples/registro.json").read_text(encoding="utf8"))

    def test_rutas(self):
        for name,r in flow.SPEC["rutas"].items():
            self.data["ruta"]=name
            self.assertEqual(flow.check(self.data,"inicio")[0],0)
            self.assertTrue(r["pasos"])
            for guide in r["guias"]:
                self.assertTrue((ROOT/"references"/(guide+".md")).is_file(),guide)

    def test_ejemplo(self):
        for event,expected in zip(flow.SPEC["eventos"],[0,0,3]):
            run=subprocess.run([sys.executable,"-B",str(ROOT/"scripts/validar_flujo.py"),"-","--evento",event],
                  input=json.dumps(self.data).encode(),capture_output=True,timeout=8)
            self.assertEqual(run.returncode,expected,run.stderr)
            self.assertEqual(json.loads(run.stdout)["evento"],event)

    def test_auditoria(self):
        self.data["autorizado"].append("editar")
        with self.assertRaises(ValueError):
            flow.check(self.data,"inicio")

    def test_campana(self):
        self.data["modo"]="implementacion"
        self.data["acciones"]=[{"tipo":"enviar","destino":"registro"}]
        with self.assertRaises(ValueError):
            flow.check(self.data,"antes_de_actuar")
        self.data["autorizado"].append("enviar")
        with self.assertRaises(ValueError):
            flow.check(self.data,"antes_de_actuar")

    def test_destino(self):
        self.data["acciones"][0]["destino"]="producción"
        with self.assertRaises(ValueError):
            flow.check(self.data,"antes_de_actuar")

    def test_evidencia(self):
        self.data["controles"][0]["evidencia"]=""
        with self.assertRaises(ValueError):
            flow.check(self.data,"entrega")

    def test_regresion(self):
        self.data["controles"][0]["estado"]="falla"
        code,r=flow.check(self.data,"entrega")
        self.assertEqual((code,r["regresiones"]),(3,[1]))

    def test_entrega_completa(self):
        self.data["controles"].pop()
        self.assertEqual(flow.check(self.data,"entrega")[0],0)

    def test_cobertura(self):
        self.data["controles"][1].update(antes="cumple",estado="no aplica")
        self.assertEqual(flow.check(self.data,"entrega")[1]["cobertura_perdida"],[2])

    def test_ambigua(self):
        with self.assertRaises(ValueError):
            json.loads('{"modo":"plan","modo":"implementacion"}',object_pairs_hook=flow.unique)
