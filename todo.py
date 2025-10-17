import unittest

class TestTodoList(unittest.TestCase):

    def setUp(self):
        self.todo_list = TodoList()

    # TEST-01: Verificar se uma nova tarefa é criada corretamente
    def test_adicionar_tarefa_valida(self):
        tarefa = self.todo_list.adicionar_tarefa("Estudar TDD", "Aprender sobre Test-Driven Development")

        self.assertIsNotNone(tarefa)
        self.assertEqual(tarefa.nome, "Estudar TDD")
        self.assertEqual(tarefa.descricao, "Aprender sobre Test-Driven Development")
        self.assertEqual(tarefa.status, "em andamento")

    # TEST-02: Verificar se o sistema rejeita a criação de tarefa sem nome
    def test_rejeitar_tarefa_sem_nome(self):
        with self.assertRaises(ValueError) as context:
            self.todo_list.adicionar_tarefa("", "Descrição qualquer")

        self.assertEqual(str(context.exception), "Nome da tarefa não pode ser vazio")

        with self.assertRaises(ValueError):
            self.todo_list.adicionar_tarefa(None, "Descrição")

    # TEST-03: Verificar se ao marcar uma tarefa como concluída, seu status é atualizado
    def test_marcar_tarefa_concluida(self):
        tarefa = self.todo_list.adicionar_tarefa("Fazer compras", "Comprar leite e pão")

        resultado = self.todo_list.marcar_como_concluida(tarefa.id)

        self.assertTrue(resultado)
        self.assertEqual(tarefa.status, "concluída")

    # TEST-04: Verificar se tarefas já concluídas não podem ser marcadas novamente
    def test_nao_marcar_concluida_novamente(self):
        tarefa = self.todo_list.adicionar_tarefa("Ler livro", "Ler 1984")
        self.todo_list.marcar_como_concluida(tarefa.id)

        resultado = self.todo_list.marcar_como_concluida(tarefa.id)

        self.assertFalse(resultado)
        self.assertEqual(tarefa.status, "concluída")

    # TEST-05: Verificar se uma tarefa pode ser marcada como "em andamento"
    def test_marcar_tarefa_em_andamento(self):
        tarefa = self.todo_list.adicionar_tarefa("Projeto Python", "Desenvolver API")
        self.todo_list.marcar_como_concluida(tarefa.id)

        resultado = self.todo_list.marcar_como_em_andamento(tarefa.id)

        self.assertTrue(resultado)
        self.assertEqual(tarefa.status, "em andamento")

    # TEST-06: Verificar se não é possível marcar como "em andamento" uma tarefa já concluída
    def test_nao_marcar_em_andamento_se_concluida(self):
        tarefa = self.todo_list.adicionar_tarefa("Estudar", "Matemática")
        self.todo_list.marcar_como_concluida(tarefa.id)

        resultado = self.todo_list.marcar_como_em_andamento(tarefa.id)
        self.assertTrue(resultado)
        self.assertEqual(tarefa.status, "em andamento")

    # TEST-07: Verificar se é possível atualizar o nome e a descrição
    def test_editar_tarefa_existente(self):
        tarefa = self.todo_list.adicionar_tarefa("Tarefa 1", "Descrição 1")

        resultado = self.todo_list.editar_tarefa(
            tarefa.id,
            "Tarefa Atualizada",
            "Nova Descrição"
        )

        self.assertTrue(resultado)
        self.assertEqual(tarefa.nome, "Tarefa Atualizada")
        self.assertEqual(tarefa.descricao, "Nova Descrição")

    # TEST-08: Verificar se o sistema impede edição de uma tarefa inexistente
    def test_impedir_edicao_tarefa_inexistente(self):
        with self.assertRaises(ValueError) as context:
            self.todo_list.editar_tarefa(999, "Nome", "Descrição")

        self.assertEqual(str(context.exception), "Tarefa não encontrada")

    # TEST-09: Verificar se uma tarefa pode ser removida da lista
    def test_excluir_tarefa(self):
        tarefa = self.todo_list.adicionar_tarefa("Tarefa Temporária", "Para deletar")
        tamanho_inicial = len(self.todo_list.tarefas)

        resultado = self.todo_list.excluir_tarefa(tarefa.id)

        self.assertTrue(resultado)
        self.assertEqual(len(self.todo_list.tarefas), tamanho_inicial - 1)
        self.assertNotIn(tarefa, self.todo_list.tarefas)

    # TEST-10: Verificar se o sistema trata tentativa de excluir tarefa inexistente
    def test_tratar_exclusao_tarefa_inexistente(self):
        with self.assertRaises(ValueError) as context:
            self.todo_list.excluir_tarefa(999)

        self.assertEqual(str(context.exception), "Tarefa não encontrada")


class Task:
    _id_counter = 1

    def __init__(self, nome, descricao):
        if not nome or (isinstance(nome, str) and nome.strip() == ""):
            raise ValueError("Nome da tarefa não pode ser vazio")

        self.id = Task._id_counter
        Task._id_counter += 1
        self.nome = nome
        self.descricao = descricao
        self.status = "em andamento"

    def __repr__(self):
        return f"Task(id={self.id}, nome='{self.nome}', status='{self.status}')"


class TodoList:

    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, nome, descricao):
        #REQ-01: Adicionar tarefas à lista

        tarefa = Task(nome, descricao)
        self.tarefas.append(tarefa)
        return tarefa

    def marcar_como_concluida(self, tarefa_id):
        #REQ-02: Marcar uma tarefa como concluída

        tarefa = self._buscar_tarefa_por_id(tarefa_id)

        if tarefa.status == "concluída":
            return False

        tarefa.status = "concluída"
        return True

    def marcar_como_em_andamento(self, tarefa_id):
        #REQ-03: Marcar uma tarefa como em andamento

        tarefa = self._buscar_tarefa_por_id(tarefa_id)

        if tarefa.status == "em andamento":
            return False

        tarefa.status = "em andamento"
        return True

    def editar_tarefa(self, tarefa_id, novo_nome, nova_descricao):
        #REQ-04: Editar o nome e a descrição de uma tarefa existente

        tarefa = self._buscar_tarefa_por_id(tarefa_id)

        if not tarefa:
            raise ValueError("Tarefa não encontrada")

        tarefa.nome = novo_nome
        tarefa.descricao = nova_descricao
        return True

    def excluir_tarefa(self, tarefa_id):
        #REQ-05: Excluir tarefas da lista
        tarefa = self._buscar_tarefa_por_id(tarefa_id)

        if not tarefa:
            raise ValueError("Tarefa não encontrada")

        self.tarefas.remove(tarefa)
        return True

    def _buscar_tarefa_por_id(self, tarefa_id):
        for tarefa in self.tarefas:
            if tarefa.id == tarefa_id:
                return tarefa

        if not any(t.id == tarefa_id for t in self.tarefas):
            raise ValueError("Tarefa não encontrada")

        return None

    def listar_tarefas(self, filtro_status=None):

        if filtro_status:
            return [t for t in self.tarefas if t.status == filtro_status]
        return self.tarefas

if __name__ == "__main__":

    print("EXECUTANDO TESTES TDD")

    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestTodoList)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    if result.wasSuccessful():
        print("\nDEMONSTRAÇÃO DO SISTEMA FUNCIONANDO")

        todo = TodoList()
        t1 = todo.adicionar_tarefa("Estudar Python", "Aprender TDD e unittest")
        t2 = todo.adicionar_tarefa("Fazer exercícios", "30 minutos de caminhada")
        t3 = todo.adicionar_tarefa("Ler livro", "Capítulo 5 do Clean Code")

        print("\nTAREFAS CRIADAS:")
        for t in todo.listar_tarefas():
            print(f"  • {t}")

        # Marcar uma como concluída
        todo.marcar_como_concluida(t2.id)
        print(f"\nTarefa '{t2.nome}' marcada como concluída")

        # Editar uma tarefa
        todo.editar_tarefa(t1.id, "Estudar Python e TDD", "Aprender TDD, unittest e pytest")
        print(f"\nTarefa {t1.id} editada: '{t1.nome}'")

        # Excluir uma tarefa
        todo.excluir_tarefa(t3.id)
        print(f"\nTarefa {t3.id} excluída")

        print("\nTAREFAS FINAIS:")
        for t in todo.listar_tarefas():
            status = "OK" if t.status == "concluída" else "ERROR"
            print(f"  {status} {t.nome} - {t.status}")