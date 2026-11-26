# Amigo invisible 🎄

1. Creá un repositorio público `amigo-invisible` en GitHub. Publicá únicamente `docs/index.html` (o el proyecto respetando `.gitignore`). En Settings → Pages → Deploy from a branch elegí `main` y `/docs`.
2. Editá `URL` en `sortear.py` con la URL de Pages. Editá participantes y año si corresponde. Opcionalmente agregá teléfonos internacionales sin + en TELEFONOS (no publiques teléfonos en GitHub).
3. Ejecutá `python3 sortear.py` desde la carpeta del proyecto (Python 3.9+, sin dependencias).
4. Abrí `privado/envios-2026.html` localmente. Pulsá cada botón, elegí el contacto si no configuraste su número y enviá. Marcá los enviados. No abras los enlaces personales ajenos.

El script no imprime resultados y evita sobrescribir el sorteo del mismo año. Guardá el panel privado para recuperar enlaces; no lo subas a GitHub. El enlace contiene los datos ofuscados mediante una máscara aleatoria incluida en el propio enlace: cualquiera que tenga el enlace puede decodificarlo, incluso sin abrir la página. No hay autenticación ni caducidad, ni garantía criptográfica de que el organizador no pueda ver los resultados. El fragmento tras # no se envía al servidor HTTP. Los resultados no están almacenados en la página pública. WhatsApp recibe el enlace al compartirlo. No hay dependencias externas ni analítica. Para el próximo año cambiá ANIO y PERSONAS y ejecutá de nuevo; los enlaces antiguos siguen funcionando mientras la página sea compatible.
