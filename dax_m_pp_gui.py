import tkinter as tk
from tkinter import filedialog, messagebox
import dax_m_prettyprint
import os

def selectPath(value):
    path = filedialog.askopenfilename(
        title="Selecione o arquivo",
        filetypes=(("Arquivo de Texto","*txt"), ("Todos os arquivos", "*.*"))
    )

    if path:
        # atualiza o valor armazenado e todos os widgets que referenciam a variavel
        value.set(path)


def inputText(window: tk.Tk, lbl_text: str, row: int, column: int, padding: int, value = None):
    lbl = tk.Label(window, text=lbl_text, padx=padding/2, pady=padding)
    lbl.grid(row=row, column=column)

    input = tk.Entry(window,width=50, textvariable=value)
    input.grid(row=row, column=column+1, ipady=3)

    return lbl, input

def processFile(path: str, output_file_name: str):
    
    if path is None or path == "":
        messagebox.showerror(title="Falha",message="Caminho invalido ou não informado!")
        return

    result = dax_m_prettyprint.format_file(input_file=path, output_file=output_file_name)

    if result:
        messagebox.showinfo(title="Status", message="Arquivo gerado com Sucesso!\n\n{}".format(output_file_name))
        folderPath = path[:path.rfind("/")]
        os.startfile(folderPath + "/" + output_file_name)
    else:
        messagebox.showerror(title="Falha",message="Falha ao gerar o arquivo!")    


mainwindow = tk.Tk()
mainwindow.title("Dax/M Prettyprint Assitant")
mainwindow.geometry("480x150")

generalPadding = 20
pathvar = tk.StringVar() #variavel especial para permitir a atualizacao do Entry

lbl_path, input_path = inputText(mainwindow, "Caminho:", 2,2,generalPadding, value = pathvar)

# foi necessario aplicar um lambda para que a funcao apenas seja executada quando o botão for pressionado
tk.Button(mainwindow, text=" Procurar ", command=lambda: selectPath(pathvar)).grid(row=2,column=4, padx=generalPadding/2) 

tk.Button(mainwindow,text="Processar Arquivo", command= lambda: processFile(path=input_path.get(), output_file_name="file_formatted.txt")).grid(row=3,column=2, padx=generalPadding, pady=generalPadding, columnspan=5, sticky="we")
# Mantem a janela aberta até que o evento de close ocorra
mainwindow.mainloop()
