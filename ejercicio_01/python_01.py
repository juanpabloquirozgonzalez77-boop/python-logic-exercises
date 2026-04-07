# /*
#  * EJERCICIO:
#  * - Crea ejemplos utilizando todos los tipos de operadores de tu lenguaje:
#  *   Aritméticos, lógicos, de comparación, asignación, identidad, pertenencia, bits...
#  *   (Ten en cuenta que cada lenguaje puede poseer unos diferentes)
#  * - Utilizando las operaciones con operadores que tú quieras, crea ejemplos
#  *   que representen todos los tipos de estructuras de control que existan
#  *   en tu lenguaje:
#  *   Condicionales, iterativas, excepciones...
#  * - Debes hacer print por consola del resultado de todos los ejemplos.
#  *
#  * DIFICULTAD EXTRA (opcional):
#  * Crea un programa que imprima por consola todos los números comprendidos
#  * entre 10 y 55 (incluidos), pares, y que no son ni el 16 ni múltiplos de 3.
#  *
#  * Seguro que al revisar detenidamente las posibilidades has descubierto algo nuevo.
#  */

def main():
    # Arimethic operators
    x = 15
    y = 2
    print("Arimethic operators")
    print(x + y)
    print(x - y)
    print(x * y)
    print(x / y)
    print(x % y)
    print(x ** y)
    print(x // y)

    # Assignment Operators 
    print("Assignment Operators")
    try :
        x = x + 3 # x += 3
        x = x - 3 # x -= 3
        x = x * 3 # x *= 3
        x = x / 3 # x /= 3
        x %= 3 # x = x % 3
        x //= 3
        x **= 3
        x &= 3  # 0101   (5) & 0011 (3) = 0001   (1)
        x |= 3  # 0101   (5) & 0011 (3) = 0001   (7)
        x ^= 3
        x >>= 3 # Divide, desplaza hacia la derecha.
        x <<= 3 # Multiplica, desplaza hacia la izquierda.
    except (TypeError) as e:
        print("Fallo:", type(e), e) # Me imagino que a identificar el tipo de error el buffer de memoria es más corto, no tiene que hacer un recorrido tan extenso para mapear el error.
    finally:
        print(x := 3) #Operador walrus es como x = 3 solo que este solo asigna y walrus asigna y devuelve el valor

    # Comparisson Operators
    x = 15
    y = 2
    print("Comparisson Operators")
    print( x == y )
    print( x != y )
    print( x > y  )
    print( x < y  )
    print( x >= y )
    print( x <= y )

    # Logical Operators
    x = 4
    print("Logical Operators")
    print( x < 5 and x < 10 )
    print( x < 5 or x < 4 )
    print( not( x < 5 and x < 10 ))

    # Identify Operators
    print("Identify Operators")
    x = 15
    y = 'epale'
    print(x is y) # Returns True if both variables are the same object
    print(x is not y) # Returns True if both variables are not the same object
    
    # Membership Operators
    print("Membership Operators")
    x = 'banana'
    y = ["apple", "banana"]
    print(x in y) # Returns True if a sequence with the specified value is present in the object
    print(x not in y) # Returns True if a sequence with the specified value is not present in the object
    
    # Bitwise Operators
    print("bitwise operators")
    x = 6
    y = 3
    print(x & y) # AND: Sets each bit to 1 if both bits are 1
    print(x | y) # OR: Sets each bit to 1 if one of two bits is 1
    print(x ^ y) # XOR: Sets each bit to 1 if only one of two bits is 1
    print(~x) # NOT: Inverts all the bits para esto python usa una fórmula: ~x = -(x + 1)
    print(x << 2) # Shift left by pushing zeros in from the right and let the leftmost bits fall off
    print(x >> 2) # Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off

    # execute_extra()

main()


def execute_extra(): 
    # números comprendidos entre 10 y 55 (incluidos), pares, y que no son ni el 16 ni múltiplos

    print("Ejercicio extra n")

    for i in range(10,56):
        if ( i != 16 ):
            if(i % 3 != 0 ):
                print(i)

