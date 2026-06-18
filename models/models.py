from p5 import *
from classes.classes import *
import copy

class Ventana (Figura):
    
    # atributo escala con valor por defecto 1.0
    def __init__(self, escala: float = 1.0):
        self.escala = escala
        self.figuras: list[Figura] = []

        self.figuras.append( 
            Cuadrado(
                borde_color="#000000", borde_grosor=2,
                width=50, height=60,
                x=0, y=0,
                relleno="#CCA12A"
            )    
        )

        self.vidrio1 = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=15, height=15,
            x=5, y=5,
            relleno="#77B9D3"
        )
        self.figuras.append(self.vidrio1)
        
        self.vidrio2 = copy.deepcopy(self.vidrio1);
        self.vidrio2.posicion.coord_x = 30
        self.vidrio2.posicion.coord_y = 5
        self.figuras.append(self.vidrio2)

        self.vidrio3 = copy.deepcopy(self.vidrio1);
        self.vidrio3.posicion.coord_x = 5
        self.vidrio3.posicion.coord_y = 30
        self.figuras.append(self.vidrio3)

        self.vidrio4 = copy.deepcopy(self.vidrio1);
        self.vidrio4.posicion.coord_x = 30
        self.vidrio4.posicion.coord_y = 30
        self.figuras.append(self.vidrio4)


        # self.vidrio2 = Cuadrado(
        #     borde_color="#000000", borde_grosor=2,
        #     width=15, height=15,
        #     x=30, y=5,
        #     relleno="#77B9D3"
        # )
        # self.vidrio3 = Cuadrado(
        #     borde_color="#000000", borde_grosor=2,
        #     width=15, height=15,
        #     x=5, y=30,
        #     relleno="#77B9D3"
        # )
        # self.vidrio4 = Cuadrado(
        #     borde_color="#000000", borde_grosor=2,
        #     width=15, height=15,
        #     x=30, y=30,
        #     relleno="#77B9D3"
        # )
        self.base = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=50, height=10,
            x=0, y=50,
            relleno="#D15C3F"
        )
        self.figuras.append(self.base)

    def dibujar(self):

        push_matrix()       # Guarda el estado actual de la matriz de dibujo
        scale(self.escala)  # Aplica la escala (0.5, 1.0, 2.0, etc.) al dibujo
        
        for figura in self.figuras:
            figura.dibujar()
            
        pop_matrix()
        # self.cuadrado_base.dibujar()
        # self.vidrio1.dibujar()
        # self.vidrio2.dibujar()
        # self.vidrio3.dibujar()
        # self.vidrio4.dibujar()
        # self.base.dibujar()