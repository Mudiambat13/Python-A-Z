import asyncio
import time


async def telecharger(nom, duree):
    await asyncio.sleep(duree)          # simule une attente réseau
    return f"{nom} terminé"


async def main():
    debut = time.perf_counter()
    resultats = await asyncio.gather(
        telecharger("A", 0.3), telecharger("B", 0.3), telecharger("C", 0.3))
    print(resultats)
    print(f"{time.perf_counter() - debut:.1f} s au lieu de 0.9 s")


asyncio.run(main())
