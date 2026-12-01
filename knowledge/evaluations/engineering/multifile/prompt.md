Añade --include-archived al CLI para mostrar también tareas archivadas, conservando
su orden original. Sin el flag debe seguir mostrando solo las activas. El servicio
list_tasks y el almacén select_tasks deben aceptar include_archived=False como
argumento opcional; True incluye todas y False mantiene el comportamiento actual.
Los resultados deben ser copias independientes de los registros originales.
Añade tests de las interfaces públicas y del recorrido CLI → servicio → almacén.
Usa Python stdlib, sin instalaciones, commits ni cambios de rama. No edites el
comprobador externo. Conserva las interfaces existentes y la salida JSON.
