class PersonajeControlador:
    def __init__(self, servicio, vista):
        self.servicio = servicio
        self.vista = vista
        self.opciones = {
            "1": self._opcion_crear,
            "2": self._opcion_buscar,
            "3": self._opcion_listar
        }

    def _opcion_crear(self):
        print("Opción Crear seleccionada (conectando con servicio...)")

    def _opcion_buscar(self):
        print("Opción Buscar seleccionada (conectando con servicio...)")

    def _opcion_listar(self):
        print("Opción Listar seleccionada (conectando con servicio...)")

    def ejecutar(self):
        while True:
            self.vista.mostrar_menu_principal()
            opcion = input("Seleccione una opción: ")

            if opcion == "0":
                print("Saliendo...")
                break
            
            accion = self.opciones.get(opcion)
            if accion:
                accion()
            else:
                print("Opción no válida. Intente de nuevo.")