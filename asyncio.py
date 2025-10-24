import asyncio

async def red():
    await asyncio.sleep(5)
    print("stop")
    
async def green():
    await asyncio.sleep(2)
    print("go")
    
async def main():
    await asyncio.gather(red(),green())
    
asyncio.run(main())