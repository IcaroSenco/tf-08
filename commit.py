# Historico de commits do Git feito com objetos.
# Cada commit guarda quem e o commit anterior (o pai), formando uma corrente
# que vai do mais novo ate o primeiro, igual a arvore de arquivos da aula,
# onde cada item conhecia a pasta onde estava.


class Commit:
    # Molde de um commit. O pai e outro objeto Commit, ou None quando este
    # e o primeiro commit do repositorio (ele nao tem ninguem antes dele).
    def __init__(self, id, mensagem, autor, pai=None):
        self.id = id
        self.mensagem = mensagem
        self.autor = autor
        self.pai = pai

    # Imprime este commit e depois pede ao pai que faca a mesma coisa.
    # O pai pede ao pai dele, e assim por diante (recursao), ate chegar no
    # primeiro commit, que nao tem pai: ali a corrente para (caso base).
    def historico(self):
        print("#" + str(self.id) + " " + self.mensagem + " (" + self.autor + ")")
        if self.pai is None:
            return
        self.pai.historico()
