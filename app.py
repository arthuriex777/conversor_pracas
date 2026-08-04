import os
import tkinter as tk
from tkinter import filedialog, messagebox


def selecionar_arquivo():
    # Abre a caixa de diálogo do sistema para escolher o arquivo
    caminho = filedialog.askopenfilename(
        title="Selecione o arquivo XML",
        filetypes=[("Arquivos XML", "*.xml"), ("Todos os arquivos", "*.*")],
    )
    if caminho:
        entry_arquivo.delete(0, tk.END)
        entry_arquivo.insert(0, caminho)


def executar_substituicao():
    caminho_arquivo = entry_arquivo.get().strip()
    palavra_chave = entry_palavra.get()
    caminho_destino = filedialog.asksaveasfilename(
        initialfile=(os.path.basename(caminho_arquivo)+"_Transformado").replace(".txt", ".xml"),
        defaultextension=".xml",
        filetypes=[("Arquivos XML", "*.xml"), ("Todos os arquivos", "*.*")],
		)

    # Validações básicas
    if not caminho_arquivo:
        messagebox.showwarning("Aviso", "Por favor, selecione um arquivo!")
        return

    if not palavra_chave or palavra_chave.strip() == "" or palavra_chave.strip() == "*Valor Padrão*":
        palavra_chave = "<DESCRICAO1>"  # Valor padrão se o usuário não fornecer uma palavra-chave

    if not os.path.exists(caminho_arquivo):
        messagebox.showerror("Erro", "O arquivo selecionado não foi encontrado.")
        return

    if not caminho_destino:
        caminho_destino = "Área de Trabalho"  # Valor padrão se o usuário não fornecer um caminho de destino

    try:
        # Lê o arquivo
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            conteudo = f.read()

        posicao = conteudo.find(palavra_chave)

        if posicao == -1:
            messagebox.showwarning(
                "Aviso",
                f"A palavra-chave '{palavra_chave}' não foi encontrada no arquivo.",
            )
            return

        # Processa a substituição
        parte_antes = conteudo[:posicao]
        parte_depois = conteudo[posicao:]
        parte_depois_modificada = parte_depois.replace(".", ",")

        conteudo_final = parte_antes + parte_depois_modificada

        # Salva as alterações
        with open(caminho_destino, "w", encoding="utf-8") as f:
            f.write(conteudo_final)

        messagebox.showinfo(
            "Sucesso", "O arquivo foi atualizado com sucesso!"
        )

    except Exception as e:
        messagebox.showerror(
            "Erro", f"Ocorreu um erro ao processar o arquivo:\n{e}"
        )


# --- CRIAÇÃO DA JANELA PRINCIPAL ---
app = tk.Tk()
app.title("Substituidor de Pontos por Vírgulas")
app.geometry("520x220")
app.resizable(False, False)

# Seção 1: Seleção de Arquivo
lbl_arquivo = tk.Label(app, text="Arquivo:", font=("Arial", 10, "bold"))
lbl_arquivo.pack(anchor="w", padx=15, pady=(15, 2))

frame_arquivo = tk.Frame(app)
frame_arquivo.pack(fill="x", padx=15)

entry_arquivo = tk.Entry(frame_arquivo, font=("Arial", 10))
entry_arquivo.pack(side="left", fill="x", expand=True, ipady=3)

btn_procurar = tk.Button(
    frame_arquivo, text="Procurar...", command=selecionar_arquivo
)
btn_procurar.pack(side="right", padx=(5, 0))

# Seção 2: Palavra-chave
lbl_palavra = tk.Label(
    app, text="A partir de qual palavra-chave?", font=("Arial", 10, "bold")
)
lbl_palavra.pack(anchor="w", padx=15, pady=(15, 2))

entry_palavra = tk.Entry(app, font=("Arial", 10))
entry_palavra.pack(fill="x", padx=15, ipady=3)
entry_palavra.insert(0, "*Valor Padrão*")  # Placeholder padrão para a palavra-chave

# Seção 3: Botão de Ação
btn_executar = tk.Button(
    app,
    text="Substituir Pontos por Vírgulas",
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    command=executar_substituicao,
)
btn_executar.pack(fill="x", padx=15, pady=20)

app.mainloop()