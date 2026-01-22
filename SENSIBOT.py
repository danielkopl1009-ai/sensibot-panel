import discord
from discord.ext import commands

# 1. Configuramos los permisos (Intents)
intents = discord.Intents.default()
intents.message_content = True  # Permite leer el comando !panel
intents.presences = True        # Permite mostrar el estado "Jugando..."
intents.members = True          # Recomendado para bots de servidor

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    # 2. Establecemos el estado "Jugando SEN$I WEED"
    await bot.change_presence(activity=discord.Game(name="SEN$I WEED"))
    print(f'¡Bot encendido como {bot.user}!')

@bot.command()
async def panel(ctx):
    # 3. Creamos el cuadro azul (Embed)
    embed = discord.Embed(
        title="𝐑𝐞𝐪𝐮𝐞𝐫𝐢𝐦𝐢𝐞𝐧𝐭𝐨𝐬 𝐃𝐚𝐧𝐢𝐞𝐥 𝐊", 
        description="By daniel k",
        color=0x0055ff 
    )
    
    # Imagen tipo Banner (Opcional: cambia el link por tu banner real)
    # embed.set_image(url="https://tu-imagen-aqui.png")
    
    # 4. Lista de opciones con tus enlaces actuales
    embed.add_field(name="Bs Cleaner :", value="[Click Aquí](https://drive.google.com/file/d/1OspRGzRfgGdHSmgfYtQygwEdcLfyo9F0/view?usp=sharing)", inline=False)
    embed.add_field(name="Requerimientos :", value="[Click Aquí](https://www.mediafire.com/file/co43bqosqjfgpua/SENSI+WEED++REQUERIMIENTO.rar/file)", inline=False)
    embed.add_field(name="Desactivar Antivirus :", value="[Click Aquí](https://drive.google.com/file/d/12Ah-thEfsR7FWsZEBgMLJxDTOSM6Edbu/view?usp=sharing)", inline=False)
    embed.add_field(name="Emulador Recomendado", value="[Click Aquí](https://discord.com/channels/1342906283874975794/1349197120355303517/1456693742575554600)", inline=False)
    embed.add_field(name="FF MAX OB52", value="[Click Aquí](https://www.mediafire.com/file/mqlcfwyt2vhpluz/Free_Fire_Max_OB52__-_%2540Danielk.xapk/file)", inline=False)
    embed.add_field(name="Paniel supreme", value="[Click Aquí](https://drive.google.com/file/d/1ZEdto1AJDxcHXJ33aKYNvZjaVdsyV5il/view?usp=sharing)", inline=False)
    
    # Enviamos el panel
    await ctx.send(embed=embed)

# 5. Token del bot
bot.run('MTQ2MzY2MjA1OTMwMzYwMDIzMQ.GR0RXS.z1VA9TZzLX40Lt0JS1dkF4MdaQfHoIInRgWSv4')