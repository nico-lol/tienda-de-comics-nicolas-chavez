from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from tienda.models import Comic, Editorial, Reserva
from tienda.forms import FormReserva, FormRegistroUsuario
import datetime
import secrets

def index(request):
    search_query = request.GET.get('q', '').strip()
    selected_editorial = request.GET.get('editorial', '')
    comics = Comic.objects.select_related('editorial').filter(disponible=True)

    if search_query:
        comics = comics.filter(titulo__icontains=search_query)
    if selected_editorial:
        comics = comics.filter(editorial__nombre=selected_editorial)

    data = {
        'comics': comics,
        'editorials': Editorial.objects.order_by('nombre'),
        'search_query': search_query,
        'selected_editorial': selected_editorial,
    }
    return render(request, 'index.html', data)

def formatear_rut(rut):
    rut_limpio = rut.replace('.', '').replace('-', '').strip().upper()
    if (
        len(rut_limpio) < 2
        or not rut_limpio[:-1].isdigit()
        or not (rut_limpio[-1].isdigit() or rut_limpio[-1] == 'K')
    ):
        return rut

    cuerpo = f'{int(rut_limpio[:-1]):,}'.replace(',', '.')
    return f'{cuerpo}-{rut_limpio[-1]}'

@login_required
def comprobante(request, id_reserva):
    reserva = get_object_or_404(
        Reserva.objects.select_related('comic'),
        id=id_reserva,
        usuario=request.user,
    )
    valor_total = reserva.comic.precio * reserva.cantidad_ejemplares
    rut_formateado = formatear_rut(reserva.rut_cliente)
    data = {
        'reserva': reserva,
        'valor_total': valor_total,
        'rut_formateado': rut_formateado,
    }
    return render(request, 'comprobante.html', data)

def generar_codigo_reserva():
    while True:
        codigo = secrets.token_hex(5).upper()
        if not Reserva.objects.filter(codigo_reserva=codigo).exists():
            return codigo

@login_required
def reservar(request, id_comic):
    comic = get_object_or_404(
        Comic,
        id=id_comic,
        disponible=True,
        stock__gt=0,
    )
    form = FormReserva()
    form.fields['id_comic'].initial = id_comic

    if request.method == 'POST':
        form = FormReserva(request.POST)
        if form.is_valid():
            cantidad_ejemplares = form.cleaned_data['cantidad_de_ejemplares']
            if cantidad_ejemplares > comic.stock:
                form.add_error(
                    'cantidad_de_ejemplares',
                    f'Solo hay {comic.stock} en el stock.',
                )
            else:
                comic.stock -= cantidad_ejemplares
                comic.save()

                reserva = Reserva()
                reserva.comic = comic
                reserva.usuario = request.user
                reserva.rut_cliente = form.cleaned_data['rut']
                reserva.cantidad_ejemplares = cantidad_ejemplares
                reserva.fecha_y_hora_reserva = datetime.datetime.now()
                reserva.codigo_reserva = generar_codigo_reserva()
                reserva.save()

                return redirect('/comprobante/' + str(reserva.id))



    data = {'form': form, 'comic': comic}
    return render(request, 'reservar.html', data)

def registrar_usuario(request):
    form = FormRegistroUsuario()
    if request.method == 'POST':
        form = FormRegistroUsuario(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
    return render(request, 'registrar.html', {'form': form})

@login_required
def mis_reservas(request):
    reservas = (
        Reserva.objects
        .filter(usuario=request.user)
        .select_related('comic')
        .order_by('-fecha_y_hora_reserva')
    )
    return render(request, 'mis_reservas.html', {'reservas': reservas})