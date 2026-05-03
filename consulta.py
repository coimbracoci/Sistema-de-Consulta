class Consulta:
    def __init__(self, paciente, medico, horario):
        self.paciente = paciente
        self.medico = medico
        self.horario_consulta = horario
    def agendar_consulta(self):
        if self.horario_consulta:
            if self.medico.medico_disponivel == True:
                self.medico.medico_disponivel == False
                return f"Agendamento confirmado! Enviaremos um email próximo da consulta."
            else:
                return f"Médico indisponível no momento."
        else:
            return f"ERRO! Digite um horário válido."
    def cancelar_consulta(self):
        if self.medico.medico_disponivel == False:
            self.medico.medico_disponivel = True
            return f"Consulta cancelada com sucesso."
        else:
            return f"Não há nenhuma consulta agendada."
    def resumo(self):
        return f"Nome do paciente: {self.paciente.nome_paciente} \nMédico: Dr.{self.medico.nome_medico} \nEspecialidade: {self.medico.especialidade} \nHorário: {self.horario_consulta}"
    