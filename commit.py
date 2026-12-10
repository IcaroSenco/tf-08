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


class Repositorio:
    # Molde de um repositorio. Ele so precisa lembrar do commit mais recente
    # (o head): os outros sao alcancados seguindo os pais a partir dele.
    # O contador entrega um id novo para cada commit criado.
    def __init__(self, nome, autor):
        self.nome = nome
        self.autor = autor
        self.head = None
        self.contador = 0

    # Procedimento: cria um commit novo em cima do head atual e passa a
    # apontar o head para ele. O contador sobe antes, para o id nunca repetir.
    def commitar(self, mensagem):
        self.contador = self.contador + 1
        novo_commit = Commit(self.contador, mensagem, self.autor, self.head)
        self.head = novo_commit

    # Mostra o historico do mais novo para o mais antigo.
    # Se ainda nao ha commit, avisa e sai cedo (retorno antecipado).
    def log(self):
        if self.head is None:
            print("Nenhum commit ainda")
            return
        self.head.historico()

    # Conta os commits andando de pai em pai a partir do head, com um while,
    # ate cair no None que fica antes do primeiro commit.
    def total_de_commits(self):
        total = 0
        atual = self.head
        while atual is not None:
            total = total + 1
            atual = atual.pai
        return total


# Teste com o meu nome e RA como autor e mensagens de um projeto real meu.
repositorio = Repositorio("laudos-sb-tech-wall", "Icaro Ferrari de Senço - 1926102")
repositorio.log()
repositorio.commitar("Cria a estrutura do gerador de laudos")
repositorio.commitar("Adiciona o modelo de laudo de talude")
repositorio.commitar("Corrige a numeracao das fotos do laudo")
repositorio.log()
print(repositorio.total_de_commits())
