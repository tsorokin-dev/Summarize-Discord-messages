import ollama
import discord
from datetime import datetime, timedelta, timezone
import asyncio

client = discord.Client()

TOKEN = ""#Your Personal token
CHANNEL_ID = #Your channel ID

@client.event
async def on_ready():
   print(f"Logged in as {client.user}")

   async def do_work():
       await client.login(TOKEN)

   channel = await client.fetch_channel()#<----Your channel Id goes into those brakets
   cutoff = datetime.now() - timedelta(hours=36)

   messages=[]
   async for msg in channel.history(after=cutoff):
       if msg.content:
           messages.append(f"{msg.author}: {msg.content}")

   chunks = [messages[i:i + 50] for i in range(0, len(messages), 50)]

   transcript = "\n".join(messages)

   summaries = []
   for chunk in chunks:
       chunk_text = "\n".join(chunk)
       resp = ollama.chat(model='llama3.1', messages=[
           {'role':'user','content':transcript}
       ])
       summaries.append(resp.message.content)

   final=ollama.chat(model='llama3.1', messages=[
       {'role':'user','content':f'Write a single unified summary from these partial summaries, Specify if the group are going to any events in the near future e.g going to the cinema:\n{"\n---\n".join(summaries)}'}
   ])

   print(final.message.content)
client.run(TOKEN)
asyncio.run(do_work())

