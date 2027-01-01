"""Plusieurs ouvriers asynchrones consomment une file."""
import asyncio


async def ouvrier(file, resultats):
    while True:
        n = await file.get()
        await asyncio.sleep(0.01)
        resultats.append(n * n)
        file.task_done()


async def traiter(nombres, ouvriers=3):
    file, resultats = asyncio.Queue(), []
    for n in nombres:
        file.put_nowait(n)
    taches = [asyncio.create_task(ouvrier(file, resultats)) for _ in range(ouvriers)]
    await file.join()
    for tache in taches:
        tache.cancel()
    return sorted(resultats)


if __name__ == "__main__":
    print(asyncio.run(traiter(range(10))))
