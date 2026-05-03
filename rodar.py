from paciente import Paciente
from medico import Medico
from consulta import Consulta

o1 = Paciente('José Antunes', '289.589.394-98', 48)
o2 = Medico('Aristides Jr.', 'Dermatologista')
o3 = Consulta(o1, o2, '14:40')
print(o3.agendar_consulta())
print(o3.cancelar_consulta())
print(o3.resumo())
print('-=-'*10)
