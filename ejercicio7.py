import time
import random
import threading
import asyncio
from multiprocessing import Process

# Función que simula una consulta a la base de datos
def consulta_bd(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} inicia ({tiempo}s)")
    time.sleep(tiempo)
    print(f"{nombre} termina")



async def consulta_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} inicia ({tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"{nombre} termina")

async def main_async():
    print("\n--- ASYNC ---")
    inicio = time.time()

    await asyncio.gather(
        consulta_async("Consulta 1"),
        consulta_async("Consulta 2"),
        consulta_async("Consulta 3")
    )

    fin = time.time()
    print("Tiempo total (async):", round(fin - inicio, 2), "s")



if __name__ == "__main__":



    print("\n--- HILOS ---")
    inicio = time.time()

    h1 = threading.Thread(target=consulta_bd, args=("Consulta 1",))
    h2 = threading.Thread(target=consulta_bd, args=("Consulta 2",))
    h3 = threading.Thread(target=consulta_bd, args=("Consulta 3",))

    h1.start()
    h2.start()
    h3.start()

    h1.join()
    h2.join()
    h3.join()

    fin = time.time()
    print("Tiempo total (hilos):", round(fin - inicio, 2), "s")



    asyncio.run(main_async())



    print("\n--- PROCESOS ---")
    inicio = time.time()

    p1 = Process(target=consulta_bd, args=("Consulta 1",))
    p2 = Process(target=consulta_bd, args=("Consulta 2",))
    p3 = Process(target=consulta_bd, args=("Consulta 3",))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    fin = time.time()
    print("Tiempo total (procesos):", round(fin - inicio, 2), "s")