import wx
import os

# --- LÓGICA DE SISTEMA (Clase de Negocio) ---
class GestorArchivos:
    """Clase para manejar la lógica de lectura del sistema operativo."""
    
    def obtener_detalles_carpeta(self, ruta):
        lista_elementos = []
        try:
            for item in os.listdir(ruta):
                ruta_completa = os.path.join(ruta, item)
                es_carpeta = os.path.isdir(ruta_completa)
                tipo = "Carpeta" if es_carpeta else "Archivo"
                
                # Obtener tamaño si es un archivo
                tamano = "-"
                if not es_carpeta:
                    bytes = os.path.getsize(ruta_completa)
                    tamano = f"{bytes / 1024:.2f} KB"
                
                lista_elementos.append({
                    'nombre': item,
                    'tipo': tipo,
                    'tamano': tamano
                })
        except PermissionError:
            return None
        return lista_elementos

# --- INTERFAZ GRÁFICA (Clase de Vista) ---
class VentanaExplorador(wx.Frame):
    def __init__(self):
        super().__init__(parent=None, title='Explorador de Archivos Simple', size=(600, 400))
        self.gestor = GestorArchivos()
        self.configurar_interfaz()
        self.Show()

    def configurar_interfaz(self):
        panel = wx.Panel(self)
        self.sizer_principal = wx.BoxSizer(wx.VERTICAL)

        # Selector de ruta
        self.btn_abrir = wx.Button(panel, label="Seleccionar Carpeta")
        self.btn_abrir.Bind(wx.EVT_BUTTON, self.al_seleccionar_carpeta)
        
        self.txt_ruta = wx.StaticText(panel, label="Ruta actual: No seleccionada")

        # Tabla de archivos
        self.lista_vista = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SUNKEN)
        self.lista_vista.InsertColumn(0, 'Nombre', width=250)
        self.lista_vista.InsertColumn(1, 'Tipo', width=100)
        self.lista_vista.InsertColumn(2, 'Tamaño', width=150)

        self.sizer_principal.Add(self.btn_abrir, 0, wx.ALL | wx.CENTER, 10)
        self.sizer_principal.Add(self.txt_ruta, 0, wx.ALL | wx.LEFT, 10)
        self.sizer_principal.Add(self.lista_vista, 1, wx.ALL | wx.EXPAND, 10)

        panel.SetSizer(self.sizer_principal)

    def al_seleccionar_carpeta(self, event):
        dialogo = wx.DirDialog(self, "Elija una carpeta", style=wx.DD_DEFAULT_STYLE)
        
        if dialogo.ShowModal() == wx.ID_OK:
            ruta = dialogo.GetPath()
            self.txt_ruta.SetLabel(f"Ruta actual: {ruta}")
            self.actualizar_lista(ruta)
        
        dialogo.Destroy()

    def actualizar_lista(self, ruta):
        self.lista_vista.DeleteAllItems()
        datos = self.gestor.obtener_detalles_carpeta(ruta)
        
        if datos is None:
            wx.MessageBox("No tienes permiso para acceder a esta carpeta.", "Error", wx.OK | wx.ICON_ERROR)
            return

        for i, item in enumerate(datos):
            index = self.lista_vista.InsertItem(i, item['nombre'])
            self.lista_vista.SetItem(index, 1, item['tipo'])
            self.lista_vista.SetItem(index, 2, item['tamano'])

if __name__ == '__main__':
    app = wx.App()
    VentanaExplorador()
    app.MainLoop()
