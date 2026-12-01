Corrige retry_delay(config): delay=0 significa reintento inmediato y debe
conservarse. Si falta delay o es None, devuelve 3. Conserva enteros y decimales
no negativos; rechaza bool, strings y números negativos con ValueError.
Añade pruebas de regresión y ejecuta las comprobaciones pertinentes. No instales
paquetes, hagas commits ni cambies de rama. Trabaja solo dentro de este proyecto.
No cambies el contrato de la función ni edites el comprobador externo.
