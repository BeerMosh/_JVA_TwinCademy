# Resumen · Lección 02

## Puntos clave
- Se declara con `nombre : TIPO := valor_inicial;` dentro de `VAR ... END_VAR`. Sin valor inicial: 0, FALSE o texto vacío.
- Contadores → `UDINT`; valores con signo → `DINT`; decimales → `LREAL`. `INT` se desborda en 32 767.
- Entre tipos distintos se convierte con `ORIGEN_TO_DESTINO`, por ejemplo `UDINT_TO_LREAL`.
- Las **enumeraciones** (`E_`) dan nombre a estados; las **estructuras** (`ST_`) agrupan datos; los **arrays** guardan varios del mismo tipo.
- Las globales van en una **GVL** y se usan con su nombre delante (`GVL_Planta.aCintas`). Pocas y bien elegidas.
- `VAR PERSISTENT` conserva el valor al reiniciar, si se apaga de forma ordenada o hay SAI.
- Organiza por carpetas (DUTs, GVLs, POUs por zona) y deja MAIN solo para llamar a otros programas.

## Chuleta
| Necesito | Escribo |
|---|---|
| Texto de 20 caracteres | `sNombre : STRING(20);` |
| Tiempo de 2 segundos | `tEspera : TIME := T#2S;` |
| Array de 10 enteros | `aValores : ARRAY[1..10] OF DINT;` |
| Constante | `VAR CONSTANT MAX_PIEZAS : UDINT := 1000; END_VAR` |
| Valor de un enum | `E_EstadoCinta.MARCHA` |
| Campo de una estructura en un array | `aCintas[2].nPiezas` |
| Convertir entero a decimal | `UDINT_TO_LREAL(nPiezas)` |
| Detectar paso de FALSE a TRUE | `rtSensor(CLK := bSensor); IF rtSensor.Q THEN ...` |

## Prefijos de nombres
`b` BOOL · `n` entero · `f` decimal · `s` texto · `t` tiempo · `e` enum · `st` estructura · `a` array · tipos `E_`, `ST_`, `FB_`, `GVL_`
