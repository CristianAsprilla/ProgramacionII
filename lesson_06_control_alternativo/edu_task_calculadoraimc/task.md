# Calculadora de IMC

El **Índice de Masa Corporal (IMC)** se calcula dividiendo el peso (en kg) entre la altura al cuadrado (en metros). Es una referencia rápida que usan los nutricionistas, por ejemplo en los centros de salud de Panamá, para clasificar el estado nutricional de una persona.

Implementa `evaluar_imc(peso, altura)` para que devuelva una cadena de texto con la categoría correcta:

| IMC | Categoría |
|---|---|
| `IMC < 18.5` | `"Bajo peso"` |
| `18.5 <= IMC < 25` | `"Normal"` |
| `25 <= IMC < 30` | `"Sobrepeso"` |
| `IMC >= 30` | `"Obesidad"` |

Valida la altura y el peso antes de calcular el IMC. Si la altura es `<= 0`, lanza `ValueError("La altura debe ser mayor a 0")`. Si el peso es `< 0`, lanza `ValueError("El peso no puede ser negativo")`. Usa `elif` para encadenar los rangos sin repetir comparaciones.
