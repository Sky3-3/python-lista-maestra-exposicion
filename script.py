# Catálogo inicial de obras de arte y sus respectivas fechas de creación
paintings = ['The Two Fridas', 'My Dress Hangs Here', 'Tree of Hope', 'Self Portrait With Monkeys']
dates = [1939, 1933, 1946, 1940]

# Combinación inicial en pares ordenados (Obra, Año)
paintings_dates = list(zip(paintings, dates))

# Inserción dinámica de nuevas piezas que se incorporan a la exposición
paintings_dates.append(('The Broken Column', 1944)) 
paintings_dates.append(('The Wounded Deer', 1946))
paintings_dates.append(('Me and My Doll', 1937))

# Generación secuencial de los números identificadores de la audioguía
audio_tour_number = list(range(1, 8)) 

# Consolidación final en la Lista Maestra (ID, (Obra, Año))
master_list = list(zip(audio_tour_number, paintings_dates))

# Impresión de control de las estructuras en la terminal
print(paintings_dates)
print(len(paintings))
print(audio_tour_number)
print(master_list)
