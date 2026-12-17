tarefas = ["Estudar Python", "Lavar a louça", "Treinar"]

while tarefas:
        try:
            #O enumerate entrega pares (número, item). Com start=1, a contagem começa em 1, que é como as pessoas contam:
            for indice, tarefa in enumerate(tarefas, start=1):
                print(f"{indice}.{tarefa}")
                
            escolha = int(input("\nDigite o número da tarefa concluída: "))
                                
            removida = tarefas.pop(escolha - 1)
                
            print(f"\nTarefa concluída: {removida}")
            print(f"Lista atualizada: {tarefas}")
        
        except IndexError:
            print("Esse número não é um indice válido")
        except ValueError:
            print("Esse valor é do tipo str")
        except Exception as erro:
            print(f"ERRO INTERNO INESPERADO: {erro}")
            
print("\nTodas as tarefas foram concluídas!")