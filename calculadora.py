#Como fazer Calculadora em Python | Python na pratica #python
#  => Disponivel em: https://www.youtube.com/watch?v=i24MxljM-Bw
#Resumo de aprendizagem:
#PASSO 1) Importação do TKinter;
#PASSO 2) Coloque o codigo desejado em uma função; (?)
#PASSO 3) Criar Janela grafica usando "tkinter"
#PASSO 4) Una o Codigo desejado a tela criada
#Apresentando a função eval (executa expressões matematicas apartir d string)

from tkinter import * # * = All. importando todos os arquivos da biblioteca
from tkinter import ttk # importando abreviações;

# ---------------- VARIÁVEIS GLOBAIS ----------------
todos_valores = ''

# ---------------- FUNÇÕES ----------------
def entrar_valores(valor):
    """Adiciona o dígito/operador clicado na string e atualiza o display."""
    global todos_valores
    todos_valores += str(valor)

    valor_texto.set(todos_valores) #exibe valores pra tela (label)


def calcular():
    resultado = eval(todos_valores)
    # print(resultado)
    valor_texto.set(resultado) #exibe o resultados na tela

def limpar_tela():
    """Limpa toda a expressão."""
    global todos_valores #importante implemantar a função global no limpar_tela, pois será aplicada em todas as outras funções;
    todos_valores = ''
    valor_texto.set('')

# ---------------- CORES ----------------
cor1 = "#273752" #azul escuro
cor2 = '#b6d0fa' #azul clarim
cor3 = '#297552' #verde escuro
cor4 = "#000000" # preto
cor5 = "#d12a2a" #Vermelo


#Criando Janela grafica:
janela =Tk()  #Chamada inicial => Chamando com: 'Tk()' pois importamos a biblioteca usando o 'from tkinter import *'
janela.title("Calculadora")
#Ajustando tamanho da janela:
janela.geometry("235x318")
#aplicando cor na janela:
# janela.config(bg=cor1)

#Dividindo o display (frame):
#Divide o display com um frame, onde width = Largura do frame (mesma largura da tla original) +
# heigth = altura do frame. 
#OBS.: bg = backgroud => define a cor do frame/tela

#frame 1
frame_tela = Frame(janela, width=235, height=50, bg=cor2) 
frame_tela.grid(column=0, row=0) #posição na qual o frameira se posicionar na tela

#frame 2
frame_corpo = Frame(janela, width=235, height=380, bg=cor1) 
frame_corpo.grid(column=0, row=1)

#Criando Label:
#padx => distancia do padding x
#relief => define o estilo do label (FLAT = liso)
#ANCHOR => ancora definida por cordenadas (N(norte), S(sul), W (leste), E(oeste)) referencia: https://www.tutorialspoint.com/python/tk_anchors.htm
valor_texto = StringVar()

app_label = Label(frame_tela, textvariable=valor_texto, width=16, height=2, font=('Ivy 18 bold'), bg=cor2)
app_label.place(x=0, y=0)

#criando botões:
#Button (1º indica o local onde o botão aparece, 2º Texto do botão, width = Largura heigth= altura)
#font = Tipo de fonte do texto
#Relief = RAISED (?)
#overrelief=RIDGE (?)
################ PRIMEIRA LINHA #################
btn1 = Button(frame_corpo, command= limpar_tela, text="C", width=11, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn1.place(x=0, y=0) #Place = Lugar => Exibe o botão na tela definidos pela posição 'x' e 'y'

# btnraiz = Button(frame_corpo, command = lambda: entrar_valores("√"), text="√", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
# btnraiz.place(x=59, y=0)

btn2 = Button(frame_corpo, command = lambda: entrar_valores("%"), text="%", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn2.place(x=118, y=0)

btn3 = Button(frame_corpo, command = lambda: entrar_valores("/"), text="/", width=5, height=2, bg=cor5, fg='#ffffff', font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn3.place(x=177, y=0)
#OBS.: fg define a cor da fonte

############## SEGUNDA LINHA ####################
btn4 = Button(frame_corpo, command = lambda: entrar_valores("7"), text="7", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn4.place(x=0, y=52)

btn5 = Button(frame_corpo, command = lambda: entrar_valores("8"), text="8", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn5.place(x=59, y=52)

btn6 = Button(frame_corpo, command = lambda: entrar_valores("9"), text="9", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn6.place(x=118, y=52)

btn7 = Button(frame_corpo, command = lambda: entrar_valores("*"), text="*", width=5, height=2, bg=cor5, fg='#ffffff', font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn7.place(x=177, y=52)
############## TERCEIRA LINHA ######################
btn8 = Button(frame_corpo, command = lambda: entrar_valores("4"), text="4", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn8.place(x=0, y=104)

btn9 = Button(frame_corpo, command = lambda: entrar_valores("5"), text="5", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn9.place(x=59, y=104)

btn10 = Button(frame_corpo, command = lambda: entrar_valores("6"), text="6", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn10.place(x=118, y=104)

btn11 = Button(frame_corpo, command = lambda: entrar_valores("-"), text="-", width=5, height=2, bg=cor5, fg='#ffffff', font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn11.place(x=177, y=104)
############## QUARTA LINHA ######################
btn12 = Button(frame_corpo, command = lambda: entrar_valores("1"), text="1", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn12.place(x=0, y=156)

btn13 = Button(frame_corpo, command = lambda: entrar_valores("2"), text="2", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn13.place(x=59, y=156)

btn14 = Button(frame_corpo, command = lambda: entrar_valores("3"), text="3", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn14.place(x=118, y=156)

btn15 = Button(frame_corpo, command = lambda: entrar_valores("+"), text="+", width=5, height=2, bg=cor5, fg='#ffffff', font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn15.place(x=177, y=156)
############## QUINTA LINHA ######################
btn16 = Button(frame_corpo, command = lambda: entrar_valores("0"), text="0", width=11, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn16.place(x=0, y=208)

btn17 = Button(frame_corpo, command = lambda: entrar_valores("."), text=".", width=5, height=2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn17.place(x=118, y=208)

btn18 = Button(frame_corpo, command= calcular, text="=", width=5, height=2, bg=cor5, fg='#ffffff', font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
btn18.place(x=177, y=208)



janela.mainloop() #ultima linha de codigo do Tkinter - permite que a tela apareça em loop para o usuario
