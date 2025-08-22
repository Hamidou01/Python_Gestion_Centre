import sys
from io import StringIO
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QTabWidget, QMessageBox, QTextEdit,
    QFormLayout, QGroupBox, QSpacerItem, QSizePolicy, QTableWidget,
    QTableWidgetItem, QHeaderView, QFrame, QDialog, QDialogButtonBox,
    QTextBrowser, QSplitter
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt, pyqtSignal

# Importation des classes métier (à adapter selon votre structure)
try:
    from Classe.Catalogue import Catalogue
    from Classe.Employes import Employe
    from Classe.Clients import Client
    from Classe.Modules import Module
except ImportError:
    # Implémentation basique si imports échouent
    class Catalogue:
        def __init__(self):
            self.employes = []
            self.clients = []
            self.modules = []

        def ajouter_employe(self, emp): self.employes.append(emp)
        def ajouter_client(self, client): self.clients.append(client)
        def ajouter_module(self, module): self.modules.append(module)
        def modifier_employe(self, matricule, nom=None, prenom=None, tel=None):
            for emp in self.employes:
                if emp.matricule == matricule:
                    if nom: emp.nom = nom
                    if prenom: emp.prenom = prenom
                    if tel: emp.telephone = tel
                    return True
            return False
        def supprimer_employe(self, matricule):
            old_len = len(self.employes)
            self.employes = [e for e in self.employes if e.matricule != matricule]
            return len(self.employes) < old_len
        def lister_employes(self):
            for emp in self.employes:
                print(f"{emp.matricule} - {emp.nom} {emp.prenom} ({emp.telephone})")
        def modifier_client(self, client_id, nom=None, prenom=None, tel=None):
            for clt in self.clients:
                if clt.id_client == client_id:
                    if nom: clt.nom = nom
                    if prenom: clt.prenom = prenom
                    if tel: clt.telephone = tel
                    return True
            return False
        def supprimer_client(self, client_id):
            old_len = len(self.clients)
            self.clients = [c for c in self.clients if c.id_client != client_id]
            return len(self.clients) < old_len
        def lister_clients(self):
            for clt in self.clients:
                print(f"{clt.id_client} - {clt.nom} {clt.prenom} ({clt.telephone})")
        def modifier_module(self, module_id, nom=None):
            for mod in self.modules:
                if mod.id_module == module_id:
                    if nom: mod.nom = nom
                    return True
            return False
        def supprimer_module(self, module_id):
            old_len = len(self.modules)
            self.modules = [m for m in self.modules if m.id_module != module_id]
            return len(self.modules) < old_len
        def lister_modules(self):
            for mod in self.modules:
                print(f"{mod.id_module} - {mod.nom}")

    class Employe:
        def __init__(self, matricule, nom, prenom, telephone):
            self.matricule = matricule
            self.nom = nom
            self.prenom = prenom
            self.telephone = telephone

    class Client:
        def __init__(self, id_client, nom, prenom, telephone):
            self.id_client = id_client
            self.nom = nom
            self.prenom = prenom
            self.telephone = telephone

    class Module:
        def __init__(self, id_module, nom):
            self.id_module = id_module
            self.nom = nom


catalogue_centre = Catalogue()


class ModernStyle:
    @staticmethod
    def get_main_stylesheet():
        return """
        QMainWindow { background-color: #f5f5f5; }
        QTabWidget::pane { border: 1px solid #c0c0c0; background:white; border-radius:8px;}
        QTabBar::tab { padding: 8px 16px; min-width: 80px; border-radius:4px 4px 0 0; }
        QTabBar::tab:selected { border-bottom: 2px solid #0078d4; font-weight: bold; background:white;}
        QPushButton { background: #0078d4; color: white; border-radius: 4px; padding:8px 16px; font-weight:bold;}
        QPushButton:hover { background: #005a9e; }
        QPushButton#deleteButton { background:#c82333; }
        QPushButton#deleteButton:hover { background:#a71e2a; }
        QLineEdit, QComboBox, QTextEdit, QTextBrowser { border: 2px solid #ddd; border-radius:4px; padding:6px 8px; font-size:14px; background:white;}
        QLineEdit:focus, QComboBox:focus { border-color: #0078d4; background:#f8f9fa; }
        QGroupBox { border: 2px solid #ccc; border-radius:8px; padding:12px; font-weight:bold; color:#0078d4; margin:8px 0;}
        QGroupBox::title { subcontrol-origin:margin; left:12px; padding-left:8px;}
        QTableWidget { border:1px solid #ddd; background:white; alternate-background-color: #f8f9fa; }
        QTableWidget::item:selected { background:#e3f2fd; color:#0d47a1; }
        QHeaderView::section { background: #f0f0f0; border:1px solid #c0c0c0; font-weight:bold; padding:8px;}
        QLabel { color:#333; font-size:13px;}
        QFrame[frameShape="4"] { color:#c0c0c0; }
        """


class CustomMessageBox:
    @staticmethod
    def success(parent, title, message):
        msg = QMessageBox(parent)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()

    @staticmethod
    def error(parent, title, message):
        msg = QMessageBox(parent)
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()

    @staticmethod
    def warning(parent, title, message):
        msg = QMessageBox(parent)
        msg.setIcon(QMessageBox.Icon.Warning)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()

    @staticmethod
    def confirm(parent, title, message):
        msg = QMessageBox(parent)
        msg.setIcon(QMessageBox.Icon.Question)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        return msg.exec() == QMessageBox.StandardButton.Yes


class EmployeeFormDialog(QDialog):
    def __init__(self, parent=None, employee=None, mode="add"):
        super().__init__(parent)
        self.employee = employee
        self.mode = mode
        self.setup_ui()

    def setup_ui(self):
        title = "Modifier l'employé" if self.mode == "edit" else "Nouvel employé"
        self.setWindowTitle(title)
        self.setModal(True)
        self.resize(400, 250)

        layout = QVBoxLayout(self)

        form_layout = QFormLayout()
        self.matricule_edit = QLineEdit()
        self.nom_edit = QLineEdit()
        self.prenom_edit = QLineEdit()
        self.telephone_edit = QLineEdit()

        form_layout.addRow("Matricule*:", self.matricule_edit)
        form_layout.addRow("Nom*:", self.nom_edit)
        form_layout.addRow("Prénom*:", self.prenom_edit)
        form_layout.addRow("Téléphone*:", self.telephone_edit)

        layout.addLayout(form_layout)

        note_label = QLabel("* Champs obligatoires")
        note_label.setStyleSheet("color: #666; font-size: 11px; font-style: italic;")
        layout.addWidget(note_label)

        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        self.ok_button = button_box.button(QDialogButtonBox.StandardButton.Ok)
        self.ok_button.setEnabled(False)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)

        self.matricule_edit.textChanged.connect(self.validate_form)
        self.nom_edit.textChanged.connect(self.validate_form)
        self.prenom_edit.textChanged.connect(self.validate_form)
        self.telephone_edit.textChanged.connect(self.validate_form)

        if self.mode == "edit" and self.employee:
            self.matricule_edit.setText(self.employee.matricule)
            self.matricule_edit.setEnabled(False)
            self.nom_edit.setText(self.employee.nom)
            self.prenom_edit.setText(self.employee.prenom)
            self.telephone_edit.setText(self.employee.telephone)

        self.validate_form()

    def validate_form(self):
        valid = all([
            self.matricule_edit.text().strip(),
            self.nom_edit.text().strip(),
            self.prenom_edit.text().strip(),
            self.telephone_edit.text().strip()
        ])
        self.ok_button.setEnabled(valid)

    def get_data(self):
        return {
            'matricule': self.matricule_edit.text().strip(),
            'nom': self.nom_edit.text().strip(),
            'prenom': self.prenom_edit.text().strip(),
            'telephone': self.telephone_edit.text().strip()
        }


class DataTableWidget(QTableWidget):
    def __init__(self, headers):
        super().__init__()
        self.headers = headers
        self.setup_table()

    def setup_table(self):
        self.setColumnCount(len(self.headers))
        self.setHorizontalHeaderLabels(self.headers)
        self.setAlternatingRowColors(True)
        self.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        header = self.horizontalHeader()
        for i in range(len(self.headers) - 1):
            header.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(len(self.headers) - 1, QHeaderView.ResizeMode.Fixed)
        self.setColumnWidth(len(self.headers) - 1, 100)

        self.verticalHeader().setVisible(False)

    def add_row(self, data, actions_widget=None):
        row = self.rowCount()
        self.insertRow(row)
        for col, value in enumerate(data):
            item = QTableWidgetItem(str(value))
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.setItem(row, col, item)
        if actions_widget:
            self.setCellWidget(row, len(self.headers) - 1, actions_widget)

    def clear_data(self):
        self.setRowCount(0)


class ActionButtonsWidget(QWidget):
    edit_clicked = pyqtSignal(object)
    delete_clicked = pyqtSignal(object)

    def __init__(self, data_object):
        super().__init__()
        self.data_object = data_object
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(4)

        edit_btn = QPushButton("✏️")
        edit_btn.setFixedSize(28, 28)
        edit_btn.setToolTip("Modifier")
        edit_btn.clicked.connect(lambda: self.edit_clicked.emit(self.data_object))

        delete_btn = QPushButton("🗑️")
        delete_btn.setFixedSize(28, 28)
        delete_btn.setToolTip("Supprimer")
        delete_btn.setObjectName("deleteButton")
        delete_btn.clicked.connect(lambda: self.delete_clicked.emit(self.data_object))

        layout.addWidget(edit_btn)
        layout.addWidget(delete_btn)
        layout.addStretch()


class EmployeeTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_app = parent
        self.setup_ui()
        self.refresh_table()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(16)

        header_layout = QHBoxLayout()

        title_label = QLabel("Gestion des Employés")
        title_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #0078d4; margin-bottom: 8px;")

        add_btn = QPushButton("➕ Nouvel Employé")
        add_btn.setObjectName("successButton")
        add_btn.clicked.connect(self.add_employee)

        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(add_btn)

        layout.addLayout(header_layout)

        search_layout = QHBoxLayout()
        search_label = QLabel("Rechercher:")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Tapez pour filtrer par nom, prénom ou matricule...")
        self.search_edit.textChanged.connect(self.filter_table)

        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_edit)

        layout.addLayout(search_layout)

        self.table = DataTableWidget(["Matricule", "Nom", "Prénom", "Téléphone", "Actions"])
        layout.addWidget(self.table)

        self.stats_label = QLabel()
        self.stats_label.setStyleSheet("color: #666; font-style: italic; margin-top: 8px;")
        layout.addWidget(self.stats_label)

    def refresh_table(self):
        self.table.clear_data()
        for employee in catalogue_centre.employes:
            actions_widget = ActionButtonsWidget(employee)
            actions_widget.edit_clicked.connect(self.edit_employee)
            actions_widget.delete_clicked.connect(self.delete_employee)
            self.table.add_row([
                employee.matricule,
                employee.nom,
                employee.prenom,
                employee.telephone
            ], actions_widget)
        self.update_stats()
        self.filter_table()

    def update_stats(self):
        total = len(catalogue_centre.employes)
        self.stats_label.setText(f"Total: {total} employé{'s' if total != 1 else ''}")

    def filter_table(self):
        search_text = self.search_edit.text().lower()
        for row in range(self.table.rowCount()):
            should_show = True
            if search_text:
                row_text = ""
                for col in range(self.table.columnCount() - 1):
                    item = self.table.item(row, col)
                    if item:
                        row_text += item.text().lower() + " "
                should_show = search_text in row_text
            self.table.setRowHidden(row, not should_show)

    def add_employee(self):
        dialog = EmployeeFormDialog(self, mode="add")
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            if any(emp.matricule == data['matricule'] for emp in catalogue_centre.employes):
                CustomMessageBox.error(self, "Erreur", f"Un employé avec le matricule '{data['matricule']}' existe déjà.")
                return
            new_emp = Employe(data['matricule'], data['nom'], data['prenom'], data['telephone'])
            catalogue_centre.ajouter_employe(new_emp)
            CustomMessageBox.success(self, "Succès", "Employé ajouté avec succès!")
            self.refresh_table()
            if self.parent_app:
                self.parent_app.refresh_dashboard()

    def edit_employee(self, employee):
        dialog = EmployeeFormDialog(self, employee, mode="edit")
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            result = catalogue_centre.modifier_employe(
                employee.matricule,
                data['nom'],
                data['prenom'],
                data['telephone']
            )
            if result:
                CustomMessageBox.success(self, "Succès", "Employé modifié avec succès!")
                self.refresh_table()
                if self.parent_app:
                    self.parent_app.refresh_dashboard()
            else:
                CustomMessageBox.error(self, "Erreur", "Impossible de modifier l'employé.")

    def delete_employee(self, employee):
        if CustomMessageBox.confirm(self, "Confirmation",
                                    f"Êtes-vous sûr de vouloir supprimer l'employé '{employee.prenom} {employee.nom}' (Matricule: {employee.matricule}) ?\n\nCette action est irréversible."):
            initial_count = len(catalogue_centre.employes)
            catalogue_centre.supprimer_employe(employee.matricule)
            if len(catalogue_centre.employes) < initial_count:
                CustomMessageBox.success(self, "Succès", "Employé supprimé avec succès!")
                self.refresh_table()
                if self.parent_app:
                    self.parent_app.refresh_dashboard()
            else:
                CustomMessageBox.error(self, "Erreur", "Impossible de supprimer l'employé.")


class DashboardTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.refresh_dashboard()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        title = QLabel("Tableau de Bord")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #0078d4; margin-bottom: 16px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        stats_layout = QHBoxLayout()
        self.emp_card = self.create_stat_card("Employés", "0", "#28a745")
        self.client_card = self.create_stat_card("Clients", "0", "#0078d4")
        self.module_card = self.create_stat_card("Modules", "0", "#ffc107")

        stats_layout.addWidget(self.emp_card)
        stats_layout.addWidget(self.client_card)
        stats_layout.addWidget(self.module_card)
        layout.addLayout(stats_layout)

        content_splitter = QSplitter(Qt.Orientation.Horizontal)

        preview_widget = QWidget()
        preview_layout = QVBoxLayout(preview_widget)
        preview_title = QLabel("Aperçu des Données")
        preview_title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        preview_layout.addWidget(preview_title)
        self.preview_area = QTextBrowser()
        self.preview_area.setMaximumHeight(300)
        preview_layout.addWidget(self.preview_area)

        actions_widget = QWidget()
        actions_layout = QVBoxLayout(actions_widget)
        actions_title = QLabel("Actions Rapides")
        actions_title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        actions_layout.addWidget(actions_title)

        refresh_btn = QPushButton("🔄 Actualiser les Données")
        refresh_btn.setObjectName("refreshButton")
        refresh_btn.clicked.connect(self.refresh_dashboard)
        actions_layout.addWidget(refresh_btn)

        export_btn = QPushButton("📊 Exporter les Statistiques")
        # export_btn.clicked.connect(...)  # à implémenter
        actions_layout.addWidget(export_btn)

        backup_btn = QPushButton("💾 Sauvegarder les Données")
        # backup_btn.clicked.connect(...)  # à implémenter
        actions_layout.addWidget(backup_btn)

        actions_layout.addStretch()
        content_splitter.addWidget(preview_widget)
        content_splitter.addWidget(actions_widget)
        content_splitter.setSizes([600, 200])
        layout.addWidget(content_splitter)

    def create_stat_card(self, title, value, color):
        card = QFrame()
        card.setFrameShape(QFrame.Shape.Box)
        card.setStyleSheet(f"background-color: white; border: 2px solid {color}; border-radius: 8px; padding: 16px;")
        layout = QVBoxLayout(card)

        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        title_label.setStyleSheet(f"color: {color};")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        value_label.setStyleSheet("color: #333;")
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setObjectName("valueLabel")

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        return card

    def refresh_dashboard(self):
        emp_count = len(catalogue_centre.employes)
        client_count = len(catalogue_centre.clients)
        module_count = len(catalogue_centre.modules)

        self.emp_card.findChild(QLabel, "valueLabel").setText(str(emp_count))
        self.client_card.findChild(QLabel, "valueLabel").setText(str(client_count))
        self.module_card.findChild(QLabel, "valueLabel").setText(str(module_count))

        self.update_preview()

    def update_preview(self):
        html_content = """
        <div style='font-family: Arial; font-size: 13px;'>
            <h3 style='color: #0078d4; margin-bottom: 16px;'>📊 Résumé du Centre de Formation</h3>
        """
        html_content += f"<p><b>Nombre d'employés :</b> {len(catalogue_centre.employes)}</p>"
        html_content += f"<p><b>Nombre de clients :</b> {len(catalogue_centre.clients)}</p>"
        html_content += f"<p><b>Nombre de modules :</b> {len(catalogue_centre.modules)}</p>"

        html_content += "<hr style='border:1px solid #ddd;'>"
        html_content += "<h4>Quelques employés :</h4><ul>"
        for emp in catalogue_centre.employes[:5]:
            html_content += f"<li>{emp.prenom} {emp.nom} (Matricule : {emp.matricule})</li>"
        html_content += "</ul>"
        html_content += "</div>"

        self.preview_area.setHtml(html_content)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion Centre Formation - Interface Moderne")
        self.resize(1100, 700)
        self.setStyleSheet(ModernStyle.get_main_stylesheet())

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        main_layout = QVBoxLayout(self.central_widget)

        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)

        self.dashboard_tab = DashboardTab(self)
        self.employee_tab = EmployeeTab(self)
       

        self.tabs.addTab(self.dashboard_tab, "Tableau de Bord")
        self.tabs.addTab(self.employee_tab, "Employés")
     
        # TODO : Ajouter onglets Clients et Modules sur le même modèle

        self.tabs.currentChanged.connect(self.on_tab_change)

    def on_tab_change(self, index):
        widget = self.tabs.widget(index)
        if widget == self.dashboard_tab:
            self.dashboard_tab.refresh_dashboard()
        elif widget == self.employee_tab:
            self.employee_tab.refresh_table()

    def refresh_dashboard(self):
        self.dashboard_tab.refresh_dashboard()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
