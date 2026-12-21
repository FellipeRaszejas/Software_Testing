Tire print novamente desmostrando onde ocorre esse funcionamento, execução e resultados descritos, além de melhorar o md
Leitura e escrita de arquivos CSV - Foco: DictReader

O módulo csv implementa classes para ler e gravar dados tabulares no formato CSV, permitindo que os programas "digam": escreva essesdados no formato preferido pelo excel ou leia os dados desse arquivo gerado pelo excel, sem conhcer os detalhes de forma exata do formato CSV do excel

Objetos:
# significa aquilo que pode ser iterado — ou seja, repetido, refeito ou percorrido passo a passo.
Reader = Retorna um objeto leitor que irá iterar sobre as linhas no csvfile fornecido. Um csvfile deve ser um iterável de strings - Similiar a listas/arquivos.
Se o csvfile for um objeto, deverá ser aberto com newline=''
Extra: parametro adicional chamado dialect: usado para definir um conjunto de parametris especificos oara um dialeto CSV especifico

Exemplo: 
import csv
with open('eggs.csv', newline='') as csvfile:
    spamreader = csv.reader(csvfile, delimiter=' ', quotechar='|')
    for row in spamreader:
        print(', '.join(row))
Spam, Spam, Spam, Spam, Spam, Baked Beans
Spam, Lovely Spam, Wonderful Spam
sendo que eggs.csv contém:

Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|

Writer = Retorma um objeto de escrita responsavel por converter os dados de usuário em strings delimitadas no objeto arquivo ou similiar.
csvfile pode ser qualquer objeto com um método write ( Se um csvfile foir um objeto arquivo, ele deve ser aberto com newfile
Pode ser definido um parametro opcional dialect usado para definir um conjunto de parÂmetris especificos para um dialeto CSV
Pode ser uma instancia de uma subclasse da classe dialect ou uma das strings retornadas pela função list_dialects
Outros argumentos opcioanis podem ser dados para substiurir um parametros de formatação individuais no dialeto atual

Um pequeno exemplo de uso:

import csv
with open('eggs.csv', 'w', newline='') as csvfile:
    spamwriter = csv.writer(csvfile, delimiter=' ',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    spamwriter.writerow(['Spam'] * 5 + ['Baked Beans'])
    spamwriter.writerow(['Spam', 'Lovely Spam', 'Wonderful Spam'])
o que escreve eggs.csv contendo:

Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|

Lista das semelhanças e tabela das diferenças:

Hora do foco:
DictReader = Cria um objeto que funcione melhor como um leitor comum, mas mapeia as informações em cada linha para dict cuja as chaves são fornecidas pelo parametro opcional fieldnames
fieldnames = sequencia
Se ele for omitido, os valores na primeira linha do arquivo f serão usados como nomes de campo e serão omitidos dos resultados. Por outro lado se for fornecido, eles serão usados e a primeira linha será incluida nos resultados. Idependentemente de como os nomes de campo são determinados. O dicionario preserva sua ordem original
Se uma linha tiver mais campos que nomes de campo, os dados restantes serão colocadosem uma lista e armazenados com o nome do campo especificado por restkey (padrão = none). Se uma linha que não tiver em branco tiver menos campos que nomes de campo. Os valores ausentes serão preenchidos com o valor restval
NOTA: Todos os outros argumentos nomeados ou opcionais são passados para a instância subjacente de reader.

Um pequeno exemplo de uso:

import csv
with open('names.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row['first_name'], row['last_name'])

Eric Idle
John Cleese

print(row)
{'first_name': 'John', 'last_name': 'Cleese'}
sendo que names.csv contém:

first_name,last_name
Eric,Idle
John,Cleese


DictWriter = Cria um objeto que funciona como um de escrita comum mas mapeia dicionarios nas linhas de saída. O parâmetro fieldnames é uma sequencia de chaves que identifcam a ordem na qual os valores no dicionario transmitidos para o metodo writenow são escritos no arquivo f.
O parametro opcional restval especifica o valor a ser escrito se o dicionario estiver com falta de uma chave em fieldnames. Se o dicionario transmitido para o método writenow contiver uma chave não encontrada em fieldnames. O parametro opcional extrasaction indica qual ação executar. Se estiver definido como raise, o valor padrão, a valueError é levatanda. Se estiver definido com "ignore", valores extras no dicionario são ignorados, quaisquer outros argumentos nomeados ou opcionais são passados para a instancia subjacente de writer

 diferentemente da classe DictReader, o parâmetro fieldnames da classe DictWriter não é opcional.

Se o argumento passado para fieldnames for um iterador, ele será convertido para uma list.

Um pequeno exemplo de uso:

import csv

with open('names.csv', 'w', newline='') as csvfile:
    fieldnames = ['first_name', 'last_name']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerow({'first_name': 'Baked', 'last_name': 'Beans'})
    writer.writerow({'first_name': 'Lovely', 'last_name': 'Spam'})
    writer.writerow({'first_name': 'Wonderful', 'last_name': 'Spam'})
o que escreve names.csv contendo:

first_name,last_name
Baked,Beans
Lovely,Spam
Wonderful,Spam