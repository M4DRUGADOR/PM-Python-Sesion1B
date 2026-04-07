from personaje_vista import PersonajeVista
from personaje_ctrl import PersonajeControlador

class PersonajeServicio:
    pass

def main():
    print(">>> 3. Entrando a la función main... ¡Todo en orden!")
    servicio = PersonajeServicio() 
    vista = PersonajeVista()
    
    controlador = PersonajeControlador(servicio, vista)
    controlador.ejecutar()

print(">>> 1. Python sí está leyendo el archivo main.py")

if __name__ == "__main__":
    print(">>> 2. Python detectó que este es el archivo principal")
    main()