import tkinter as tk
from tkinter import ttk, messagebox

class CalculadoraImpedancia:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Impedância")
        
        # Dimensões da janela
        largura = 500
        altura = 450
        
        # Centralizar a janela no monitor
        self.centralizar_janela(root, largura, altura)
        self.root.resizable(False, False)

        # Estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # --- Título ---
        lbl_titulo = tk.Label(root, text="Dimensionamento de Aterramento", 
                              font=("Arial", 16, "bold"), fg="#333")
        lbl_titulo.pack(pady=15)

        # --- Frame de Entradas ---
        frame_input = ttk.LabelFrame(root, text="Dados de Entrada", padding=15)
        frame_input.pack(fill="x", padx=20, pady=5)

        # Variáveis de Controle (Valores padrão)
        self.var_s_antiga = tk.DoubleVar(value=300.0)
        self.var_s_nova = tk.DoubleVar(value=2500.0)
        self.var_v_linha = tk.DoubleVar(value=13.8)
        self.var_x_percent = tk.DoubleVar(value=4.5)

        # Criar campos
        self.criar_campo(frame_input, "Potência do Trafo/Reator (kVA):", self.var_s_antiga, 0)
        self.criar_campo(frame_input, "Potência Base do Sistema (kVA):", self.var_s_nova, 1)
        self.criar_campo(frame_input, "Tensão de Linha (kV):", self.var_v_linha, 2)
        self.criar_campo(frame_input, "Reatância (X) na base do Trafo (%):", self.var_x_percent, 3)

        # --- Frame de Botões ---
        frame_botoes = tk.Frame(root)
        frame_botoes.pack(pady=15)

        btn_calc = ttk.Button(frame_botoes, text="CALCULAR IMPEDÂNCIA", command=self.calcular)
        btn_calc.pack(side=tk.LEFT, padx=5, ipadx=10, ipady=5)

        btn_eq = ttk.Button(frame_botoes, text="EQUAÇÕES", command=self.mostrar_equacoes)
        btn_eq.pack(side=tk.LEFT, padx=5, ipadx=10, ipady=5)

        # --- Frame de Resultados ---
        frame_result = ttk.LabelFrame(root, text="Resultado", padding=15)
        frame_result.pack(fill="both", expand=True, padx=20, pady=5)

        # Configuração da caixa de texto para exibir apenas o resultado final limpo
        self.txt_resultado = tk.Text(frame_result, height=3, width=40, state="disabled",
                                     font=("Consolas", 12, "bold"), bg="#f0f0f0", bd=0)
        self.txt_resultado.pack(fill="both", expand=True, pady=5)

    def centralizar_janela(self, janela, largura, altura):
        # Obtém a largura e altura da tela do monitor
        largura_tela = janela.winfo_screenwidth()
        altura_tela = janela.winfo_screenheight()

        # Calcula a posição x e y para centralizar
        x = (largura_tela // 2) - (largura // 2)
        y = (altura_tela // 2) - (altura // 2)

        # Define a geometria
        janela.geometry(f'{largura}x{altura}+{x}+{y}')

    def criar_campo(self, parent, texto, variavel, linha):
        lbl = ttk.Label(parent, text=texto, font=("Arial", 10))
        lbl.grid(row=linha, column=0, sticky="w", pady=5)
        entry = ttk.Entry(parent, textvariable=variavel, width=15)
        entry.grid(row=linha, column=1, sticky="e", pady=5)

    def obter_dados(self):
        """Método auxiliar para pegar e validar dados"""
        s_antiga_kva = self.var_s_antiga.get()
        s_nova_kva = self.var_s_nova.get()
        v_kv = self.var_v_linha.get()
        x_pct = self.var_x_percent.get()

        if s_antiga_kva == 0:
            raise ValueError("A potência do trafo não pode ser zero.")
            
        return s_antiga_kva, s_nova_kva, v_kv, x_pct

    def calcular(self):
        try:
            s_antiga_kva, s_nova_kva, v_kv, x_pct = self.obter_dados()

            # Cálculos Matemáticos
            v_base = v_kv * 1000
            s_base_antiga_va = s_antiga_kva * 1000
            
            # Z Base na potência do equipamento
            z_base_ohms = (v_base ** 2) / s_base_antiga_va
            
            # X Real em Ohms
            x_ohms = (x_pct / 100) * z_base_ohms

            # Formatação solicitada: Apenas X Real, sem espaços extras
            texto_saida = f"X real de aterramento: {x_ohms:.4f} Ω"

            # Atualizar display
            self.txt_resultado.config(state="normal")
            self.txt_resultado.delete(1.0, tk.END)
            self.txt_resultado.insert(tk.END, texto_saida)
            self.txt_resultado.config(state="disabled")

        except tk.TclError:
            messagebox.showerror("Erro", "Por favor, insira apenas números válidos.")
        except ValueError as ve:
            messagebox.showerror("Erro Matemático", str(ve))

    def mostrar_equacoes(self):
        try:
            # Recalcula para garantir que o memorial mostre os dados atuais da tela
            s_antiga_kva, s_nova_kva, v_kv, x_pct = self.obter_dados()
            
            # Cálculos passo a passo
            v_base = v_kv * 1000
            s_base_antiga_va = s_antiga_kva * 1000
            z_base_ohms = (v_base ** 2) / s_base_antiga_va
            x_ohms = (x_pct / 100) * z_base_ohms
            
            # Cálculo auxiliar de mudança de base (para demonstrar no memorial)
            razao = s_nova_kva / s_antiga_kva
            x_pct_nova = x_pct * razao

            # Criar janela de memorial
            top = tk.Toplevel(self.root)
            top.title("Memorial de Cálculo Detalhado")
            self.centralizar_janela(top, 600, 550)
            
            # Conteúdo do Memorial
            texto_memorial = (
                f"=== MEMORIAL DE CÁLCULO ===\n\n"
                f"1. DADOS DE ENTRADA\n"
                f"   Potência Reator (S_placa): {s_antiga_kva} kVA\n"
                f"   Tensão de Linha (V_ll):    {v_kv} kV\n"
                f"   Impedância Placa (X%):     {x_pct} %\n"
                f"   Base do Sistema (S_new):   {s_nova_kva} kVA\n\n"
                
                f"2. CÁLCULO FÍSICO (Determinação de Ohms)\n"
                f"   O valor em Ohms depende apenas dos dados de placa.\n\n"
                f"   A) Impedância Base (Z_base):\n"
                f"      Z_base = (V_ll * 1000)² / (S_placa * 1000)\n"
                f"      Z_base = ({v_base:.0f})² / {s_base_antiga_va:.0f}\n"
                f"      Z_base = {z_base_ohms:.4f} Ω\n\n"
                
                f"   B) Reatância Real (X_real):\n"
                f"      X_real = (X% / 100) * Z_base\n"
                f"      X_real = ({x_pct} / 100) * {z_base_ohms:.4f}\n"
                f"      X_real = {x_ohms:.4f} Ω  <-- RESULTADO FINAL\n\n"
                
                f"--------------------------------------------------\n"
                f"3. CÁLCULO RELATIVO (Mudança de Base)\n"
                f"   Este cálculo serve apenas para parametrizar softwares.\n   Não altera o valor físico em Ohms.\n\n"
                f"   Fator de Conversão = S_new / S_placa\n"
                f"   Fator = {s_nova_kva} / {s_antiga_kva} = {razao:.4f}\n\n"
                f"   X_novo% = X_antigo% * Fator\n"
                f"   X_novo% = {x_pct} * {razao:.4f} = {x_pct_nova:.2f} %\n"
            )

            txt_eq = tk.Text(top, font=("Consolas", 10), padx=10, pady=10)
            txt_eq.pack(fill="both", expand=True)
            txt_eq.insert(tk.END, texto_memorial)
            txt_eq.config(state="disabled")

        except ValueError:
            messagebox.showwarning("Aviso", "Preencha os campos com valores válidos antes de ver as equações.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraImpedancia(root)
    root.mainloop()