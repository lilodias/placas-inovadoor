# placas-inovadoor

O sistema consiste em uma aplicação desktop que gerencia a entrada de componentes para reparo. Ele garante que cada placa receba um identificador único sequencial, facilitando a organização do estoque de manutenção e a consulta posterior de históricos de defeitos.
Este software foi concebido como uma solução de automação interna para a Inovadoor, visando reduzir erros de preenchimento e otimizar o tempo de resposta da equipe de manutenção.



---- Principais funcionalidades ----
Interface gráfica intuitiva para operação em ambiente de fábrica.

Lógica de incrementação automática de IDs baseada no prefixo do modelo (V7E ou INV).

Registro de data, descrição técnica do problema e status do componente.

Persistência de dados em formato CSV para integração direta com Excel e LibreOffice Calc.
-----------------------------------------------------------------------------------------

O software foi construído em Python utilizando as seguintes bibliotecas:

 Pandas: Responsável pela manipulação da tabela de dados e persistência dos registros.

 Tkinter: Utilizada para o desenvolvimento da interface de usuário (GUI).

OS e Datetime: Bibliotecas nativas para gestão de arquivos e registros temporais.

----------------------------------------------------------------------------------------
