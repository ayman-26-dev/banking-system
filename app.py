import customtkinter as ctk



class CompteBancaire:
    def __init__(self, titulaire, solde, devise="MAD"):
        self.titulaire = titulaire
        self.solde = solde
        self.devise = devise

    """afficher de l'argent """
    def afficher(self):
        print(f"Titulaire : {self.titulaire} | Solde : {self.solde} {self.devise}")

    """deposer de l'argent """
    def deposer(self, montant):
        
            self.solde = self.solde + montant
            print(f"Dépôt de {montant} {self.devise} effectué")

    """retirer de l'argent """
    def retirer(self, montant):
        if montant > 0:
            if montant <= self.solde:
                self.solde = self.solde - montant
                print(f"Retrait de {montant} {self.devise} effectué")
            else:
                print("Solde insuffisant")
        else:
            print("Le montant doit être positif")
    """transférer de l'argent """
    def transferer(self,autre_compte, montant):
        if montant > 0 and montant <= self.solde:
            self.sold = self.solde - montant
            autre_compte = self.solde + montant
            print(f"Mr/Mme.{self.titulaire} votre transfer effectué {montant} {self.devise} | Votre solde maintenant {self.sold}")
        else:
            print(f"votre solde {self.solde}{self.devise} c'est insuffisant")
    def __del__(self):
        print(f"Compte fermé : {self.titulaire}")


# GUI WRAPPER 



class BankingApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🏦 Banking System")
        self.geometry("460x620")
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.accounts = []
        self.selected = 0
        self.history = []

        self._build_setup()

    def _build_setup(self):
        """Setup screen — user enters names for 2 accounts"""
        self.setup_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.setup_frame.pack(expand=True, fill="both", padx=40, pady=60)

        ctk.CTkLabel(self.setup_frame, text="🏦 Banking System",
                      font=("Segoe UI", 28, "bold"), text_color="#10B981").pack(pady=(20, 5))
        ctk.CTkLabel(self.setup_frame, text="Create two accounts to test transfers",
                      font=("Segoe UI", 13), text_color="#888").pack(pady=(0, 25))

        ctk.CTkLabel(self.setup_frame, text="Account 1 Name:", font=("Segoe UI", 13),
                      text_color="#aaa").pack(anchor="w")
        self.name1_entry = ctk.CTkEntry(self.setup_frame, font=("Segoe UI", 15),
                                        placeholder_text="Enter name 1", height=40)
        self.name1_entry.pack(fill="x", pady=(3, 15))

        ctk.CTkLabel(self.setup_frame, text="Account 2 Name:", font=("Segoe UI", 13),
                      text_color="#aaa").pack(anchor="w")
        self.name2_entry = ctk.CTkEntry(self.setup_frame, font=("Segoe UI", 15),
                                        placeholder_text="Enter name 2", height=40)
        self.name2_entry.pack(fill="x", pady=(3, 20))

        ctk.CTkButton(self.setup_frame, text="Start Simulator", font=("Segoe UI", 16, "bold"),
                       height=45, corner_radius=12,
                       fg_color="#10B981", hover_color="#059669",
                       command=self._start).pack(fill="x")

    def _start(self):
        name1 = self.name1_entry.get().strip() or "Account 1"
        name2 = self.name2_entry.get().strip() or "Account 2"

        # Create 2 accounts with 0 MAD default balance
        self.accounts = [
            CompteBancaire(name1, 0),
            CompteBancaire(name2, 0)
        ]
        
        self.setup_frame.destroy()
        self._build_ui()
        self._update_ui()

    def _build_ui(self):
        # Title
        ctk.CTkLabel(self, text="🏦 Banking System", font=("Segoe UI", 26, "bold"),
                      text_color="#10B981").pack(pady=(15, 3))

        # Account selector
        acc_frame = ctk.CTkFrame(self, fg_color="transparent")
        acc_frame.pack(pady=(10, 5), padx=25, fill="x")

        self.acc_btns = []
        for i, acc in enumerate(self.accounts):
            btn = ctk.CTkButton(acc_frame, text="",
                                 font=("Segoe UI", 13), height=50, corner_radius=12,
                                 fg_color="#1a3e1a" if i == 0 else "#1a1a2e",
                                 hover_color="#2a3e2a",
                                 command=lambda idx=i: self._select_account(idx))
            btn.pack(side="left", expand=True, fill="x", padx=4)
            self.acc_btns.append(btn)

        # Balance display (same as afficher())
        self.balance_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 30, "bold"),
                                           text_color="#10B981")
        self.balance_label.pack(pady=(10, 0))
        self.owner_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 13),
                                         text_color="#666")
        self.owner_label.pack()

        # Action tabs
        tab_frame = ctk.CTkFrame(self, fg_color="#1a1a1e", corner_radius=10)
        tab_frame.pack(pady=(10, 5), padx=25, fill="x")

        self.action_var = ctk.StringVar(value="deposit")
        for val, label in [("deposit", "💰 Deposit"), ("withdraw", "💸 Withdraw"),
                           ("transfer", "🔄 Transfer")]:
            ctk.CTkRadioButton(tab_frame, text=label, variable=self.action_var, value=val,
                                font=("Segoe UI", 12), radiobutton_width=16,
                                radiobutton_height=16,
                                command=self._update_transfer_info).pack(
                side="left", expand=True, pady=8)

        # Amount input
        input_frame = ctk.CTkFrame(self, fg_color="transparent")
        input_frame.pack(pady=5, padx=25, fill="x")
        ctk.CTkLabel(input_frame, text="Amount (MAD):", font=("Segoe UI", 12),
                      text_color="#aaa").pack(anchor="w")
        self.amount_entry = ctk.CTkEntry(input_frame, font=("Segoe UI", 15),
                                          placeholder_text="Enter amount", height=38)
        self.amount_entry.pack(fill="x", pady=(3, 0))

        # Transfer info
        self.transfer_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 12),
                                            text_color="#06B6D4")

        # Action button
        self.action_btn = ctk.CTkButton(self, text="Execute", font=("Segoe UI", 16, "bold"),
                                         height=42, corner_radius=12,
                                         fg_color="#10B981", hover_color="#059669",
                                         command=self._execute)
        self.action_btn.pack(pady=(5, 5), padx=25, fill="x")

        # Feedback
        self.feedback_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 13, "bold"))
        self.feedback_label.pack(pady=(0, 5))

        # Transaction history
        ctk.CTkLabel(self, text="TRANSACTION HISTORY", font=("Segoe UI", 10),
                      text_color="#555").pack(anchor="w", padx=30)
        self.history_box = ctk.CTkTextbox(self, height=110, font=("Consolas", 11),
                                           fg_color="#0d0d12", corner_radius=10,
                                           state="disabled")
        self.history_box.pack(pady=(3, 10), padx=25, fill="x")

    def _select_account(self, idx):
        self.selected = idx
        self._update_ui()
        self.feedback_label.configure(text="")

    def _update_ui(self):
        acc = self.accounts[self.selected]
        # Same as afficher(): Titulaire : {self.titulaire} | Solde : {self.solde} {self.devise}
        self.balance_label.configure(text=f"Solde : {acc.solde:,.0f} {acc.devise}")
        self.owner_label.configure(text=f"Titulaire : {acc.titulaire}")

        for i, btn in enumerate(self.acc_btns):
            a = self.accounts[i]
            btn.configure(text=f"{a.titulaire}\n{a.solde:,.0f} {a.devise}",
                          fg_color="#1a3e1a" if i == self.selected else "#1a1a2e")

        self._update_transfer_info()

    def _update_transfer_info(self):
        if self.action_var.get() == "transfer":
            other = self.accounts[1 - self.selected]
            self.transfer_label.configure(text=f"→ Transfer to: {other.titulaire}")
            self.transfer_label.pack(before=self.action_btn, pady=(0, 3))
        else:
            self.transfer_label.pack_forget()

    def _execute(self):
        text = self.amount_entry.get()
        try:
            montant = float(text)
        except ValueError:
            self.feedback_label.configure(text="⚠️ Enter a valid number", text_color="#FF6B6B")
            return

        acc = self.accounts[self.selected]
        action = self.action_var.get()

        if action == "deposit":
            # Same as: acc.deposer(montant)
            if montant > 0:
                acc.deposer(montant)
                msg = f"Dépôt de {montant} {acc.devise} effectué"
                self.feedback_label.configure(text=f"✅ {msg}", text_color="#10B981")
                self.history.insert(0, msg)
            else:
                self.feedback_label.configure(text="⚠️ Le montant doit être positif", text_color="#FF6B6B")

        elif action == "withdraw":
            # Same as: acc.retirer(montant)
            if montant > 0:
                if montant <= acc.solde:
                    acc.retirer(montant)
                    msg = f"Retrait de {montant} {acc.devise} effectué"
                    self.feedback_label.configure(text=f"✅ {msg}", text_color="#10B981")
                    self.history.insert(0, msg)
                else:
                    self.feedback_label.configure(text="⚠️ Solde insuffisant", text_color="#FF6B6B")
            else:
                self.feedback_label.configure(text="⚠️ Le montant doit être positif", text_color="#FF6B6B")

        else:
            # Same as: acc.transferer(autre_compte, montant)
            other = self.accounts[1 - self.selected]
            if montant > 0 and montant <= acc.solde:
                acc.solde -= montant
                other.solde += montant
                msg = f"Mr/Mme.{acc.titulaire} votre transfer effectué {montant} {acc.devise}"
                self.feedback_label.configure(text=f"✅ {msg}", text_color="#06B6D4")
                self.history.insert(0, msg)
            else:
                self.feedback_label.configure(
                    text=f"⚠️ votre solde {acc.solde}{acc.devise} c'est insuffisant",
                    text_color="#FF6B6B")

        self.amount_entry.delete(0, "end")
        self._update_ui()
        self._update_history()

    def _update_history(self):
        self.history_box.configure(state="normal")
        self.history_box.delete("1.0", "end")
        for item in self.history[:15]:
            self.history_box.insert("end", f"• {item}\n")
        self.history_box.configure(state="disabled")


if __name__ == "__main__":
    app = BankingApp()
    app.mainloop()
