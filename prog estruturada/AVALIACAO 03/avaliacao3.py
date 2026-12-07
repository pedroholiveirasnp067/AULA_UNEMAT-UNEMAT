"""
Sistema de cálculo de médias e situação acadêmica de alunos.

Autores:
	- Pedro Henrique de Oliveira
	
Disciplina:
	- Programação Estruturada
"""

def calcular_media(nota1,nota2,nota3):
    """Calcula a média aritmética de três notas.

    Args:
        nota1 (float): Primeira nota do aluno.
        nota2 (float): Segunda nota do aluno.
        nota3 (float): Terceira nota do aluno.

    Returns:
        float: Média aritmética das três notas.
    """

    return (nota1 + nota2 + nota3) / 3

def definir_situacao(media):
    """Define a situação do aluno de acordo com sua média.

    Args:
        media (float): Média final do aluno.

    Returns:
        str: Situação do aluno: 'Aprovado', 'Exame' ou 'Reprovado'.
    """

    if media >= 6.0:
        return 'Aprovado'
    elif media >= 4.0:
        return 'Exame'
    
    return 'Reprovado'

def carregar_arquivo(arquivo_entrada):
    """Carrega os dados dos alunos de um arquivo de texto.

    Args:
        arquivo_entrada (str): Caminho do arquivo que contém os dados dos alunos.

    Returns:
        list: Lista contendo os dados de cada aluno, separados por ponto e vírgula.
    """

    with open(arquivo_entrada, 'r') as arquivo:
        linhas = arquivo.readlines()

    return [linha.strip().split(';') for linha in linhas]

def salvar_arquivo(arquivo_saida):
    """Separa os alunos por situação e salva os resultados em arquivos.

    Args:
        arquivo_saida (list): Lista contendo nome, média e situação de cada aluno.

    Returns:
        bool: True se os arquivos forem salvos com sucesso ou False caso ocorra algum erro durante o processo.
    """

    try:
        aprovados = [resultado for resultado in arquivo_saida if resultado[2] == 'Aprovado']
        exames = [resultado for resultado in arquivo_saida if resultado[2] == 'Exame']
        reprovados = [resultado for resultado in arquivo_saida if resultado[2] == 'Reprovado']

        with open('aprovados.txt', 'w') as arquivo:
            for resultado in aprovados:
                arquivo.write(f'{resultado[0]};{resultado[1]:.1f};{resultado[2]}\n')

        with open('exames.txt', 'w') as arquivo:
            for resultado in exames:
                arquivo.write(f'{resultado[0]};{resultado[1]:.1f};{resultado[2]}\n')

        with open('reprovados.txt', 'w') as arquivo:
            for resultado in reprovados:
                arquivo.write(f'{resultado[0]};{resultado[1]:.1f};{resultado[2]}\n')

        return True

    except:
        print('Erro ao salvar os arquivos de saída.')
        return False

if __name__ == '__main__':  
    lista_dados = carregar_arquivo('notas_300_alunos.txt')

    lista_resultados = []

    for dados in lista_dados:
        nome = dados[0]

        media = calcular_media(float(dados[1]), float(dados[2]), float(dados[3]))
        situacao = definir_situacao(media)
        lista_resultados.append((nome, media, situacao))

    save = salvar_arquivo(lista_resultados)

    if save:
        print('Arquivos de saída salvos com sucesso.')