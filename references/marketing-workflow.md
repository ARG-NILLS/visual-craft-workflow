# Marketing de productos digitales

## Activación

Usá esta referencia cuando el usuario pida estrategia, comunicación, adquisición, conversión, activación, retención o medición para un producto, servicio digital o experiencia web. Si pide solo diseño visual, omití las etapas comerciales que no aporten.

## Insumos

Reutilizá el contexto confirmado: producto y etapa, audiencia, necesidad, alternativas, objeciones, lenguaje real de clientes, posicionamiento, oferta, precio vigente, canales, recursos, voz, datos de rendimiento, restricciones y objetivo de negocio. Separá hechos, supuestos, preguntas y datos faltantes. No inventes cifras, testimonios, presupuestos, capacidades ni resultados.

## Elegí los grupos pertinentes

1. **Estrategia:** investigación, segmentos, alternativas, posicionamiento, oferta, precios y lanzamiento.
2. **Contenido:** voz, mensajes, textos, edición, piezas, video y calendario editorial.
3. **Adquisición:** SEO y búsqueda con IA, tiendas de aplicaciones, anuncios, redes, prospección, alianzas, comunidad, prensa y eventos.
4. **Conversión y activación:** páginas, formularios, registro, onboarding, promociones y mejoras de plan.
5. **Retención y recomendación:** email, SMS o WhatsApp, recuperación, cancelación, referidos y expansión.
6. **Operación y medición:** analítica, atribución, experimentos, coordinación comercial y procesos recurrentes.

No ejecutes todos los grupos por defecto. Elegí por objetivo, etapa, audiencia, recursos, canal y evidencia disponible. En trabajos combinados, mantené una sola propuesta de valor y una sola fuente de verdad para mensajes, marca y datos.

## Método

1. Escribí el objetivo y el público en términos concretos.
2. Identificá el problema, la alternativa actual y la razón verificable para elegir el producto.
3. Elegí una acción prioritaria y el mecanismo por el que podría mover el objetivo.
4. Definí entregable, responsable o recurso necesario y una métrica útil. Para analítica, acordá evento, denominador, cohorte, ventana de tiempo y atribución; revisá integridad y privacidad. Si faltan datos de base, proponé cómo obtenerlos.
5. Distinguí recomendación de resultado: el impacto esperado es una hipótesis hasta medirlo.
6. Para pruebas, definí hipótesis, métrica principal, controles de daño y criterio de decisión. No declares un ganador por muestras pequeñas ni inventes significancia.
7. Si varias plataformas se adjudican conversiones, contrastá los totales con una fuente operativa como pedidos o leads confirmados. Reportá por separado conversiones únicas y crédito atribuido, con modelo, ventana y canales sin cobertura. Una diferencia entre canales no demuestra impacto incremental.
8. Para contenido, anuncios, publicaciones o mensajes, revisá audiencia, canal, voz, hechos, destino y consentimiento. No publiques, envíes, compres tráfico ni cambies campañas en vivo sin autorización explícita.

## Etiquetado UTM

Usá UTMs cuando el objetivo incluya identificar tráfico de campañas externas y el producto ya tenga una herramienta de analítica donde revisar esos datos. No agregues parámetros a todos los enlaces por defecto.

1. Revisá la convención de nombres, la plataforma de analítica, el etiquetado automático, las redirecciones y los parámetros que el destino ya utiliza. Conservá la convención existente.
2. Para etiquetado manual, definí `utm_source`, `utm_medium` y `utm_campaign`. Agregá `utm_id` si hay un identificador estable; `utm_content` para distinguir piezas o ubicaciones; y `utm_term` para términos de campañas pagas cuando corresponda.
3. Para una convención nueva, preferí minúsculas. Si hay campañas activas, conservá las mayúsculas de los valores históricos. Acordá y documentá cualquier migración. Los valores UTM distinguen mayúsculas de minúsculas y las variantes pueden fragmentar los informes.
4. Conservá parámetros existentes, codificación y fragmento. Colocá la consulta antes de `#`. Si una clave ya tiene otro valor, explicá el conflicto antes de sobrescribirla. Evitá duplicados y comprobá las redirecciones. Alineá `utm_medium` con la clasificación de canales de la herramienta configurada.
5. No uses UTMs para medir clics internos de navegación. Usá eventos o mecanismos de medición ya definidos por el proyecto.
6. No incluyas nombres, correos, teléfonos, identificadores personales, datos sensibles ni secretos en parámetros UTM.

Ejemplo ilustrativo: `https://example.com/servicios?utm_source=instagram&utm_medium=paid_social&utm_campaign=lanzamiento-2026&utm_content=video-a`.

Ejemplo con campaña activa. Para `https://example.com/demo?plan=pro&utm_campaign=DemoSur#agenda`, mantené `DemoSur`. Si corresponden los otros dos valores, el enlace queda `https://example.com/demo?plan=pro&utm_campaign=DemoSur&utm_source=boletin&utm_medium=email#agenda`. La recepción queda pendiente hasta observarla.

Registrá enlace de origen, destino final y evento esperado. Si existe un entorno de prueba y tenés permiso, recorré el enlace desde el canal o un contexto limpio hasta la acción de prueba.

La etiqueta en la URL no demuestra que la analítica la haya recibido ni que una conversión se atribuya correctamente. Verificá el destino, la persistencia de parámetros, la captura en la herramienta y el evento relevante. Si no hay acceso o datos suficientes, informá el límite y dejá la medición como pendiente. Para nomenclatura y comportamiento de GA4, contrastá la [guía oficial de campañas](https://support.google.com/analytics/answer/10917952?hl=es); evitá datos personales según sus [pautas de privacidad](https://support.google.com/analytics/answer/6366371?hl=es).

## Entregable

Según el pedido, entregá una estrategia priorizada, mensajes y piezas, un recorrido de adquisición a retención, un plan de medición o una lista de experimentos. Cada recomendación incluirá objetivo, acción, recurso necesario, métrica y evidencia faltante.

## Comprobaciones

Contrastá afirmaciones con producto y fuentes disponibles. Revisá que llamada a la acción, formulario, evento analítico y destino representen la misma tarea. Verificá privacidad, consentimiento y funcionamiento real cuando estén dentro del alcance. Si no tenés datos, acceso a la plataforma o volumen suficiente, declaralo y no presentes la hipótesis como resultado.
