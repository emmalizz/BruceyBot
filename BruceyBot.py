from asyncio.windows_events import NULL
import os
from urllib import response
import discord
from discord.ext import commands, tasks
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
import datetime

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

bot = commands.Bot(intents=discord.Intents.all(),command_prefix='!', help_command=None)

times = [
    datetime.time(hour=3, second=30),
    datetime.time(hour=7, second=30),
    datetime.time(hour=11, second=30),
    datetime.time(hour=15, second=30),
    datetime.time(hour=19, second=30),
    datetime.time(hour=23, second=30)
  ]

def login():
  user = os.getenv('USER'),
  passw = os.getenv('PASS')
  login_url = 'https://www.grundos.cafe/login/?next=/'
  with requests.Session() as sess:
    req = sess.get(login_url).text
    html = BeautifulSoup(req, 'html.parser')
    csrf = html.find('input', {'name': 'csrfmiddlewaretoken'}).attrs['value']
    button = html.find('input', {'name': 'button'}).attrs['value']
    payload = {
        'csrfmiddlewaretoken': csrf,
        'username': user,
        'password': passw
        }
    header_info = {
      'Origin' : 'https://www.grundos.cafe',
      'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.76',
      'Content-Type' : 'application/x-www-form-urlencoded',
      'Accept' : 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
      'Referer' : 'https://www.grundos.cafe/login/?next=/',
      'Accept-Encoding' : 'gzip, deflate, br',
      'Accept-Language' : 'en-US,en;q=0.9'
        }
    response = sess.post(login_url, data=payload, headers=header_info)
    if (response.status_code == 200):
      return sess
   
sess = login()

@bot.command(name='louie', brief="Sends lil Louie's handsome face.")
async def Louie(ctx):
  await ctx.send('<:shocker:999439030397710427>')
    
@bot.command(name='ht', brief="Provides a link to the Hidden Tower.")
async def HiddenTower(ctx):
  await ctx.send('https://www.grundos.cafe/faerieland/hiddentower/729/')

@bot.command(name='plu', brief="Provides a link to the requested pet.")
async def PetLookUp(ctx, pet_name: str):
  await ctx.send('https://www.grundos.cafe/petlookup/?pet_name=' + pet_name)
  
@bot.command(name='userlook', brief="Provides the userlookup of the requested user.")
async def UserLookup(ctx, user_name: str):
  await ctx.send('https://www.grundos.cafe/userlookup/?user=' + user_name)
  
@bot.command(name='edit', brief="Provides a link to edit your profile.")
async def Edit(ctx):
  await ctx.send('https://www.grundos.cafe/help/profile/')
  
@bot.command(name='editpp', brief="Provides link to edit pet pages.")
async def EditPetPage(ctx):
  await ctx.send('https://www.grundos.cafe/editpage/')
  
@bot.command(name='desc', brief="Provides a link to edit pet descriptions.")
async def EditDescription(ctx):
  await ctx.send('https://www.grundos.cafe/editdescription/')
    
@bot.command(name='brucey', brief="Provides the list of commands and their descriptions.")
async def Help(ctx):
  result = '```\n'
  all_commands = bot.all_commands
  for cmd in sorted(all_commands):
    result += '!' + cmd + '\n' + '\t' + all_commands[cmd].brief +'\n'
  result += '```'
  await ctx.send(result)

@bot.command(name='rainbow', brief="Provides an image of the requested species and color. (format !rainbow color species)")
async def RainbowPoolRequest(ctx, pet_color: str, pet_species: str):
  resp = sess.get('https://www.grundos.cafe/rainbowpool/neopetcolours/?species=' + pet_species + '&colour=' + pet_color)
  if 'ERROR :' in resp.text:
    await ctx.send('Color/species combo not found.')
  else:
    await ctx.send('https://grundoscafe.b-cdn.net/pets/happy/' + pet_species + '_' + pet_color + '.gif')

async def GetWCInfoTimed():
      channel = bot.get_channel(1151646848428290060)
      response = sess.get('https://www.grundos.cafe/games/challenges/')
      games = ''
      AllGames = ['Advert Attack', 'Attack of the Revenge', 'Carnival of Terror', 'Destruct-O-Match II', 'Dubloon Disaster', 'Escape from Meridell Castle',
                  'Extreme Herder', 'Faerie Bubbles', 'Faerie Cloud Racers', 'Ice Cream Machine', 'Jelly Blobs of Doom', 'Korbats Lab', 'Meepit Juice Break',
                  'Meerca Chase II', 'Sutek&#x27;s Tomb', 'Ultimate Bullseye', 'Volcano Run', 'Zurroball']
      for game in AllGames:
         if (game in response.text):
            games += game + '\n'
      await channel.send('@everyone a new World Challenge is starting now! \n ```The games:\n' + games + '```')
        
async def GetWCInfo(ctx):
    if ('The next competition starts at' in response.text):
        await ctx.send("There is no World Challenge happening right now.")

@tasks.loop(time=times)
async def WorldChallenge():
    await GetWCInfoTimed()

@bot.command(name="wc", brief="Tells you what games are present in the current World Challenge if there is one going on.")
async def WorldChallengeRequest(ctx):
    await GetWCInfo()

@WorldChallenge.before_loop
async def WorldChallenge_before():
  await bot.wait_until_ready()
  
@bot.event
async def on_ready():
  if not (WorldChallenge.is_running()):
    WorldChallenge.start()
    
print(datetime.datetime.now())
bot.run(TOKEN)
