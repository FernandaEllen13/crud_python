# estrutura de dados:
alunos = []
cont_id = {}

# geração matrícula
def create_id(curso):
    if curso not in cont_id:
        cont_id[curso] = 1
    else:
        cont_id[curso] += 1
    return f"{curso}{cont_id[curso]}"

def create_stud():
    nome = input("Digite seu nome: ")
    email = input("Digite seu email: ")
    curso = input("Digite seu curso: ").upper()
    matricula = create_id(curso)
    
    aluno = {"nome": nome, "email": email, "curso": curso, "matricula": matricula}
    alunos.append(aluno)
    
    print(f"Aluno cadastrado com sucesso! Matrícula: {matricula}")

def read_stud():
    if not alunos:
        print("Nenhum aluno cadastrado")
    else:
        for aluno in alunos:
            print(f"Nome: {aluno['nome']} | Email: {aluno['email']} | "
                  f"Curso: {aluno['curso']} | Matrícula: {aluno['matricula']}")
        print()

def update_stud():
    mat = input("Digite a matrícula do aluno que deseja atualizar: ")
    for aluno in alunos:
        if aluno["matricula"] == mat:
            print(f"Aluno encontrado: {aluno['nome']} - {aluno['curso']}")
            aluno["nome"] = input("Novo nome: ") or aluno["nome"]
            aluno["email"] = input("Novo e-mail: ") or aluno["email"]
            novo_curso = input("Novo curso: ").upper() or aluno["curso"]
            
            # caso o aluno altere o curso é gerado nova matrícula
            if novo_curso != aluno["curso"]:
                aluno["curso"] = novo_curso
                aluno["matricula"] = create_id(novo_curso)
                
            else:
                aluno["curso"] = novo_curso
            
            print("Aluno atualizado com sucesso!")
            return
    print("Aluno não encontrado.")

def rmv_stud():
    mat = input("Digite a matrícula do aluno que deseja remover: ")
    for aluno in alunos:
        if aluno["matricula"] == mat:
            alunos.remove(aluno)
            print("Aluno removido com sucesso")
            return
    print("Aluno não encontrado.")

def main():
    while True:
        print("===== Sistema de Alunos =====")
        print("1. Cadastrar aluno")
        print("2. Listar alunos")
        print("3. Atualizar aluno")
        print("4. Deletar aluno")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            create_stud()
        elif opcao == "2":
            read_stud()
        elif opcao == "3":
            update_stud()
        elif opcao == "4":
            rmv_stud()
        elif opcao == "5":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida, tente novamente.")

# Executar o programa
main()
