from django.core.exceptions import ValidationError

def validar_rut(rut):
    limpio = rut.replace('.', '').replace('-', '').strip().upper()
    if len(limpio) < 2 or not limpio[:-1].isdigit():
        raise ValidationError('RUT inválido.')

    cuerpo, dv = limpio[:-1], limpio[-1]
    suma = 0
    multiplicador = 2
    for digito in reversed(cuerpo):
        suma += int(digito) * multiplicador
        multiplicador = 2 if multiplicador == 7 else multiplicador + 1

    resto = 11 - (suma % 11)
    esperado = '0' if resto == 11 else 'K' if resto == 10 else str(resto)
    if dv != esperado:
        raise ValidationError('El dígito verificador del RUT no es válido.')