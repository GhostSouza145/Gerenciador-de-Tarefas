import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime
import customtkinter as ctk

# Configurar aparência
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class GerenciadorTarefasGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("🎯 TaskFlow - Gerenciador de Tarefas")
        self.root.geometry("1200x700")
        self.root.minsize(1000, 600)
        
        self.arquivo = "tarefas.json"
        self.tarefas = self.carregar_tarefas()
        
        # Variáveis de controle
        self.filtro_atual = "Todas"
        self.ordenacao_atual = "Prioridade"
        
        self.criar_widgets()
        self.atualizar_lista()
        self.atualizar_estatisticas()
    
    def carregar_tarefas(self):
        if os.path.exists(self.arquivo):
            try:
                with open(self.arquivo, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def salvar_tarefas(self):
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.tarefas, f, ensure_ascii=False, indent=2)
    
    def criar_widgets(self):
        # Frame principal
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Layout em grid
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(0, weight=1)
        
        # Painel lateral esquerdo
        self.criar_painel_esquerdo(main_frame)
        
        # Painel principal direito
        self.criar_painel_direito(main_frame)
    
    def criar_painel_esquerdo(self, parent):
        # Frame esquerdo
        left_frame = ctk.CTkFrame(parent)
        left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        # Título
        title_label = ctk.CTkLabel(
            left_frame, 
            text="🎯 TaskFlow", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Subtítulo
        subtitle_label = ctk.CTkLabel(
            left_frame,
            text="Sua produtividade em primeiro lugar",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        subtitle_label.pack(pady=(0, 20))
        
        # Formulário de nova tarefa
        form_frame = ctk.CTkFrame(left_frame)
        form_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(form_frame, text="➕ Nova Tarefa", font=ctk.CTkFont(weight="bold")).pack(pady=10)
        
        # Descrição
        ctk.CTkLabel(form_frame, text="Descrição:").pack(anchor="w")
        self.descricao_entry = ctk.CTkEntry(form_frame, placeholder_text="Digite a descrição da tarefa...")
        self.descricao_entry.pack(fill="x", pady=(5, 10))
        self.descricao_entry.bind("<Return>", lambda e: self.adicionar_tarefa())
        
        # Categoria
        ctk.CTkLabel(form_frame, text="Categoria:").pack(anchor="w")
        self.categoria_combo = ctk.CTkComboBox(
            form_frame, 
            values=["Trabalho", "Estudos", "Pessoal", "Saúde", "Casa", "Outros"]
        )
        self.categoria_combo.pack(fill="x", pady=(5, 10))
        self.categoria_combo.set("Trabalho")
        
        # Prioridade
        ctk.CTkLabel(form_frame, text="Prioridade:").pack(anchor="w")
        prioridade_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        prioridade_frame.pack(fill="x", pady=(5, 10))
        
        self.prioridade_var = tk.StringVar(value="Média")
        prioridades = [("🔴 Alta", "Alta"), ("🟡 Média", "Média"), ("🟢 Baixa", "Baixa")]
        
        for text, value in prioridades:
            ctk.CTkRadioButton(
                prioridade_frame, 
                text=text, 
                variable=self.prioridade_var, 
                value=value
            ).pack(side="left", padx=(0, 10))
        
        # Data limite
        ctk.CTkLabel(form_frame, text="Data Limite (DD/MM/AAAA):").pack(anchor="w")
        self.data_limite_entry = ctk.CTkEntry(form_frame, placeholder_text="Opcional...")
        self.data_limite_entry.pack(fill="x", pady=(5, 15))
        
        # Botão adicionar
        self.adicionar_btn = ctk.CTkButton(
            form_frame,
            text="Adicionar Tarefa",
            command=self.adicionar_tarefa,
            fg_color="#2E8B57",
            hover_color="#3CB371"
        )
        self.adicionar_btn.pack(fill="x", pady=5)
        
        # Estatísticas
        stats_frame = ctk.CTkFrame(left_frame)
        stats_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(stats_frame, text="📊 Estatísticas", font=ctk.CTkFont(weight="bold")).pack(pady=10)
        
        self.stats_text = ctk.CTkTextbox(stats_frame, height=120)
        self.stats_text.pack(fill="x", padx=10, pady=(0, 10))
        self.stats_text.configure(state="disabled")
    
    def criar_painel_direito(self, parent):
        # Frame direito
        right_frame = ctk.CTkFrame(parent)
        right_frame.grid(row=0, column=1, sticky="nsew")
        
        # Barra de controles
        controls_frame = ctk.CTkFrame(right_frame)
        controls_frame.pack(fill="x", padx=20, pady=20)
        
        # Filtros
        filtros_frame = ctk.CTkFrame(controls_frame, fg_color="transparent")
        filtros_frame.pack(fill="x", pady=5)
        
        ctk.CTkLabel(filtros_frame, text="Filtrar:").pack(side="left", padx=(0, 10))
        
        filtros = ["Todas", "Pendentes", "Concluídas"]
        self.filtro_var = tk.StringVar(value="Todas")
        
        for filtro in filtros:
            ctk.CTkRadioButton(
                filtros_frame,
                text=filtro,
                variable=self.filtro_var,
                value=filtro,
                command=self.atualizar_lista
            ).pack(side="left", padx=(0, 10))
        
        # Ordenação e pesquisa
        ordenacao_frame = ctk.CTkFrame(controls_frame, fg_color="transparent")
        ordenacao_frame.pack(fill="x", pady=5)
        
        ctk.CTkLabel(ordenacao_frame, text="Ordenar por:").pack(side="left", padx=(0, 10))
        
        ordenacoes = ["Prioridade", "Data", "Categoria"]
        self.ordenacao_var = tk.StringVar(value="Prioridade")
        
        self.ordenacao_combo = ctk.CTkComboBox(
            ordenacao_frame,
            values=ordenacoes,
            variable=self.ordenacao_var,
            command=self.atualizar_lista,
            width=120
        )
        self.ordenacao_combo.pack(side="left", padx=(0, 20))
        
        # Barra de pesquisa
        ctk.CTkLabel(ordenacao_frame, text="🔍 Pesquisar:").pack(side="left", padx=(20, 10))
        self.pesquisa_entry = ctk.CTkEntry(ordenacao_frame, placeholder_text="Digite para pesquisar...", width=150)
        self.pesquisa_entry.pack(side="left")
        self.pesquisa_entry.bind("<KeyRelease>", lambda e: self.atualizar_lista())
        
        # Lista de tarefas
        lista_frame = ctk.CTkFrame(right_frame)
        lista_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Criar um frame para a treeview com scrollbar
        tree_frame = ctk.CTkFrame(lista_frame)
        tree_frame.pack(fill="both", expand=True)
        
        # Treeview para lista de tarefas
        columns = ("status", "id", "descricao", "prioridade", "categoria", "data_limite", "acoes")
        self.treeview = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=15
        )
        
        # Configurar cabeçalhos
        headers = {
            "status": "Status",
            "id": "ID", 
            "descricao": "Descrição",
            "prioridade": "Prioridade",
            "categoria": "Categoria",
            "data_limite": "Data Limite",
            "acoes": "Ações"
        }
        
        widths = {
            "status": 80,
            "id": 60, 
            "descricao": 300,
            "prioridade": 100,
            "categoria": 100,
            "data_limite": 120,
            "acoes": 150
        }
        
        for col in columns:
            self.treeview.heading(col, text=headers[col])
            self.treeview.column(col, width=widths[col], anchor="center")
        
        # Aplicar estilo moderno
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#2a2d2e",
            foreground="white",
            fieldbackground="#2a2d2e",
            borderwidth=0,
            rowheight=25
        )
        style.configure("Treeview.Heading", 
                       background="#3b3b3b", 
                       foreground="white",
                       relief="flat")
        style.map("Treeview", background=[('selected', '#1f6aa5')])
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.treeview.yview)
        self.treeview.configure(yscrollcommand=scrollbar.set)
        
        self.treeview.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind duplo clique
        self.treeview.bind("<Double-1>", self.alterar_status_tarefa)
    
    def adicionar_tarefa(self):
        descricao = self.descricao_entry.get().strip()
        if not descricao:
            messagebox.showwarning("Aviso", "Por favor, digite uma descrição para a tarefa!")
            return
        
        # Validar data
        data_limite = self.data_limite_entry.get().strip()
        if data_limite:
            try:
                datetime.strptime(data_limite, "%d/%m/%Y")
            except ValueError:
                messagebox.showwarning("Aviso", "Formato de data inválido! Use DD/MM/AAAA")
                return
        
        tarefa = {
            "id": len(self.tarefas) + 1,
            "descricao": descricao,
            "concluida": False,
            "prioridade": self.prioridade_var.get(),
            "categoria": self.categoria_combo.get(),
            "data_criacao": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "data_limite": data_limite if data_limite else None
        }
        
        self.tarefas.append(tarefa)
        self.salvar_tarefas()
        self.atualizar_lista()
        self.atualizar_estatisticas()
        
        # Limpar campos
        self.descricao_entry.delete(0, tk.END)
        self.data_limite_entry.delete(0, tk.END)
        
        messagebox.showinfo("Sucesso", "Tarefa adicionada com sucesso!")
    
    def atualizar_lista(self):
        # Limpar lista
        for item in self.treeview.get_children():
            self.treeview.delete(item)
        
        # Aplicar filtros
        tarefas_filtradas = self.tarefas.copy()
        
        # Filtro por status
        if self.filtro_var.get() == "Pendentes":
            tarefas_filtradas = [t for t in tarefas_filtradas if not t["concluida"]]
        elif self.filtro_var.get() == "Concluídas":
            tarefas_filtradas = [t for t in tarefas_filtradas if t["concluida"]]
        
        # Filtro por pesquisa
        pesquisa = self.pesquisa_entry.get().lower()
        if pesquisa:
            tarefas_filtradas = [t for t in tarefas_filtradas if pesquisa in t["descricao"].lower()]
        
        # Ordenação
        if self.ordenacao_var.get() == "Prioridade":
            ordem_prioridade = {"Alta": 3, "Média": 2, "Baixa": 1}
            tarefas_filtradas.sort(key=lambda x: (-ordem_prioridade[x["prioridade"]], x["id"]))
        elif self.ordenacao_var.get() == "Data":
            tarefas_filtradas.sort(key=lambda x: x["data_limite"] or "9999", reverse=True)
        elif self.ordenacao_var.get() == "Categoria":
            tarefas_filtradas.sort(key=lambda x: x["categoria"])
        
        # Adicionar à treeview
        for tarefa in tarefas_filtradas:
            status = "✅" if tarefa["concluida"] else "⏳"
            prioridade_emoji = {"Alta": "🔴", "Média": "🟡", "Baixa": "🟢"}[tarefa["prioridade"]]
            
            self.treeview.insert(
                "", "end",
                values=(
                    status,
                    tarefa["id"],
                    tarefa["descricao"],
                    f"{prioridade_emoji} {tarefa['prioridade']}",
                    tarefa["categoria"],
                    tarefa["data_limite"] or "Sem data",
                    "Duplo-clique para alterar"
                )
            )
    
    def alterar_status_tarefa(self, event):
        selection = self.treeview.selection()
        if not selection:
            return
            
        item = selection[0]
        valores = self.treeview.item(item, "values")
        id_tarefa = int(valores[1])
        
        tarefa = next((t for t in self.tarefas if t["id"] == id_tarefa), None)
        if tarefa:
            tarefa["concluida"] = not tarefa["concluida"]
            if tarefa["concluida"]:
                tarefa["data_conclusao"] = datetime.now().strftime("%d/%m/%Y %H:%M")
            self.salvar_tarefas()
            self.atualizar_lista()
            self.atualizar_estatisticas()
    
    def atualizar_estatisticas(self):
        total = len(self.tarefas)
        concluidas = sum(1 for t in self.tarefas if t["concluida"])
        pendentes = total - concluidas
        
        # Estatísticas por categoria
        categorias = {}
        for tarefa in self.tarefas:
            cat = tarefa["categoria"]
            categorias[cat] = categorias.get(cat, 0) + 1
        
        stats_text = f"""📋 Total de Tarefas: {total}
✅ Concluídas: {concluidas}
⏳ Pendentes: {pendentes}

📈 Progresso: {(concluidas/total*100) if total > 0 else 0:.1f}%

📂 Por Categoria:
"""
        for categoria, quantidade in categorias.items():
            stats_text += f"   {categoria}: {quantidade}\n"
        
        self.stats_text.configure(state="normal")
        self.stats_text.delete("1.0", "end")
        self.stats_text.insert("1.0", stats_text)
        self.stats_text.configure(state="disabled")
    
    def executar(self):
        self.root.mainloop()

# Executar aplicação
if __name__ == "__main__":
    app = GerenciadorTarefasGUI()
    app.executar()