#  Primeiro de tudo para uma criação de um ambiente virtual, verificar o powershell como administrador o comando:
# 	Get-ExecutionPolicy e verificar sua situação
# 	Set-ExecutionPolicy AllSigned -Force para habilitar

#  Primeiro precisa criar a pasta venv no vscode >>Ver >>terminal com o comando:
# 	python -m venv venv

#  Agora para ativar o ambiente virtual
# 	.\venv\Scripts\activate


# Este código imprime palavras separadas por asteriscos (*) 
# e adiciona "!!" no final da primeira linha
print('abc', 'def', sep='*', end='\n!!')  # Mostra "abc*def" e pula linha com "!!"
print('ghi', 'jkl')  # Mostra "ghi jkl" na linha seguinte
