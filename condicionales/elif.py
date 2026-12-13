ingreso_mensual = 120000
gasto_mensual = 8000

#elif anidados
if ingreso_mensual >= 100000:
    if  ingreso_mensual - gasto_mensual < 0:
        print("estas en deficit")
    elif ingreso_mensual - gasto_mensual > 3000:
        print("vas bien")    
    else:
        print("gastas demasiado")
elif ingreso_mensual > 1000:
    print("estas bien en lantam")
elif ingreso_mensual > 500:
    print("estas bien en argentina")
elif ingreso_mensual > 300:
    print("estas bien en venezuela")
else:
    print("eres pobre")