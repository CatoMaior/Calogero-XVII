from graphics import *
from math import *
from random import randint, randrange, shuffle
from time import sleep
from itertools import combinations
import pickle
import os


# CONSTANTS**********************************
outputN = 4
inputN = 8
nodeN = 4
shootSpeed = 14
playerSpeed = 5
genomaN = 30

# END CONSTANTS DECLARATION******************

class bullet:
    def __init__(self):
        self.angle = 0
        self.bl = Circle(Point(-5, -5), 10)
        self.bl.setFill("red")

    def draw(self):
        self.bl.undraw()
        self.bl.draw(window)

    def Myundraw(self):
        self.bl.undraw()

    def MygetX(self):
        return self.bl.getCenter().getX()

    def MygetY(self):
        return self.bl.getCenter().getY()

    def setPos(self, px, py):
        self.bl.move(px - self.bl.getCenter().getX(), py - self.bl.getCenter().getY())

    def setAngle(self, angle):
        self.angle = angle

    def update(self):
        self.bl.move(cos(radians(self.angle))*shootSpeed, sin(radians(self.angle))*shootSpeed)


bul = bullet()
bul2 = bullet()
bul.Myundraw()

#DECLARE CLASS PLAYER***************************
class Player:

    def __init__(self, angle, centerCirclePosX, centerCirclePosY, bodyColor):
        self.subiti = 1
        self.shooted = 1
        self.angle = angle
        self.centerCirclePosX = centerCirclePosX
        self.centerCirclePosY = centerCirclePosY
        self.bodyColor = bodyColor
        self.body = Circle(Point(self.centerCirclePosX, self.centerCirclePosY), 30)
        self.body.setOutline(self.bodyColor)
        self.body.setFill(self.bodyColor)
        self.eye = Circle(Point(self.centerCirclePosX + 30 * cos(self.angle),
                                self.centerCirclePosY + 30 * sin(self.angle)), 10)
        self.eye.setFill("black")
        self.X = self.centerCirclePosX
        self.Y = self.centerCirclePosY
        self.draw()
    
    def draw(self):
        self.body.undraw()
        self.body.draw(window)
        self.eye.undraw()
        self.eye.draw(window)

    def rotate(self, direction):
        if direction == 1:
            self.angle -= 2
            self.eye.move(30*cos(radians(self.angle))-30*cos(radians(self.angle+2)), 30*sin(radians(self.angle))-30*sin(radians(self.angle+2)))
        elif direction == -1:
            self.angle += 2
            self.eye.move(30*cos(radians(self.angle))-30*cos(radians(self.angle-2)), 30*sin(radians(self.angle))-30*sin(radians(self.angle-2)))


    def shoot(self):
        if (self == player1):
            if (not((bul.MygetX() > 0)and(bul.MygetX() < 1280)))or(not((bul.MygetY() > 0)and(bul.MygetY() < 720))):
                bul.setPos(self.eye.getCenter().getX(), self.eye.getCenter().getY())
                bul.draw()
                bul.setAngle(self.angle)
            self.shooted += 1
        else:
            if (bul2.MygetX() < 0)or(bul2.MygetX() > 1280)or(bul2.MygetY() < 0)or(bul2.MygetY() > 720):
                bul2.setPos(self.eye.getCenter().getX(), self.eye.getCenter().getY())
                bul2.draw()
                bul2.setAngle(self.angle)
        
    def move(self):
        self.X = (self.X + cos(radians(self.angle))*playerSpeed)
        self.Y = (self.Y + sin(radians(self.angle))*playerSpeed)
        if (self.X < 150):
            self.X = 150
        if (self.X > 1280):
            self.X = 1280
        if (self.Y < 0):
            self.Y = 0
        if (self.Y > 600):
            self.Y = 600

    def update(self):
        self.body.move(self.X - self.body.getCenter().getX(), self.Y - self.body.getCenter().getY())
        self.eye.move(self.X - self.eye.getCenter().getX() + 30*cos(radians(self.angle)), self.Y - self.eye.getCenter().getY() + 30*sin(radians(self.angle)))
        if ((self == player1)and((sqrt((self.X - bul2.MygetX())**2 + (self.Y - bul2.MygetY())**2))<35))or((self == player2)and((sqrt((self.X - bul.MygetX())**2 + (self.Y - bul.MygetY())**2))<35)):
            self.subiti += 1
            if (self == player1):
                bul2.setPos(-100, -100)
                bul2.Myundraw()
            if (self == player2):
                bul.setPos(-100, -100)
                bul.Myundraw()

# DECLARE CLASS NODE *************************
class Node:

    def __init__(self, nOutput):
        self.output = nOutput
        self.ks = []
        self.randomizeKs()
        
    def randomizeKs(self):
        self.ks = []
        while len(self.ks) < inputN:
            self.ks.append(randrange(-100, 100) / 10)      
            
    
            
# DECLARE CLASS GENOMA *************************
class Genoma:
    def __init__(self):
        self.fitness = 0
        self.nodes = []
        while len(self.nodes) < nodeN:
                self.nodes.append(Node(len(self.nodes)))
                
# DECLARE CLASS POPULATION *************************
class Population:
    def __init__(self):
        self.genomas = []
        self.lastFitnessAvg = ""
        while len(self.genomas) < genomaN:
            self.genomas.append(Genoma())

    def getSurvivors(self, numSurv):
        fitnesses = []
        surv = []
        i = 0
        for k in self.genomas:
            fitnesses.append(k.fitness)
        while i < numSurv:
            maxFit = max(fitnesses)
            j = 0
            for k in fitnesses:
                if k == maxFit:
                    surv.append(self.genomas[j])
                    self.genomas[j].fitness = -99999
                    i += 1
                    break
                else:
                    j += 1
        i = 0
        for n in surv:
            n.fitness = 0
        return surv
    
    def getSon(self, couple):
        son = Genoma()
        for n in range(outputN):
            son.nodes[n].ks = []
        i = 0
        while i < outputN:
            j = 0
            while j < inputN:
                temp_k = (couple[0].nodes[i].ks[j] + couple[1].nodes[i].ks[j]) / 2
                if randint(0, 3) == 0:
                    temp_k += (randrange(-50, 50) / 10)
                elif randint(0, 4) == 0:
                    temp_k = randrange(-100, 100) / 10
                j += 1
                son.nodes[i].ks.append(temp_k)
            i += 1 
        return son

    def evolve(self):
        print("Started evolving.")
        fitnessAvg = 0
        for i in range(len(self.genomas)):
            fitnessAvg += self.genomas[i].fitness
        fitnessAvg /= len(self.genomas)
        fitnessAvg = str(fitnessAvg)
        try:
            fitnessAvg = fitnessAvg[0: fitnessAvg.index(".") + 2]
            self.lastFitnessAvg = fitnessAvg
        except:
            print("Because the save file was old, a new population with the same genomas is being created.\nThis is due to a recent Calogero update.")
            oldGenomas = self.genomas
            self = Population()
            self.genomas = oldGenomas
            self.lastFitnessAvg = fitnessAvg
        print("Set lastFitnessAvg to " + self.lastFitnessAvg)
        survivors = self.getSurvivors(5)
        partners = self.getSurvivors(20)
        for k in range(5):
            del partners[0]
        couples = list(combinations(survivors + partners, 2))
        shuffle(couples)
        couples = couples[:25]
        i = 0
        while i < 25:
            survivors.append(self.getSon(couples[i]))
            i += 1
        self.genomas = survivors
        print("Evolution successiful.")
        save(self)
        
# END CLASSES DECLARATION ***********************

# OUTPUT ELABORATION***********************
def elaboraOutput(output):
    if (output[1] < 0)and(output[0] > 0):
        player1.rotate(1)
    elif (output[1] > 0)and(output[0] < 0):
        player1.rotate(-1)
    if (output[2] >= 0):
        player1.shoot()
    if (output[3] >= 0):
        player1.move()

def save(obj):
    with open(nameSave, "wb") as populationSave:
        pickle.dump(obj, populationSave, pickle.HIGHEST_PROTOCOL)
        print("Population saved as " + nameSave + ".")

def getFitnessAvg(population):
    populationLoaded = pickleLoad(population)
    try:
        return populationLoaded.lastFitnessAvg
    except:
        return("Old save. Has not a last fitness value.")

def pickleLoad(pkl):
    with open(pkl, "rb") as elementLoad:
        element_load = pickle.load(elementLoad)
        return element_load  

def loadPopulation():
    file = open("banner.txt", "r")
    banner = file.read()
    file.close()
    print(banner + "\n\n")
    sleep(0.6)
    print("Loading...\n")
    files = []
    for file in os.listdir("./"):
        if file.endswith(".pkl"):
            files.append(file)
    sleep(1)
    if len(files) > 0:
        print("Found " + str(len(files)) + " files.\n")
        sleep(0.1)
        i = 0
        for file in files:
            print(str(i + 1) + "    " + file + "    Fitness average: " + getFitnessAvg(file))
            i += 1
            sleep(0.1)
        print("\nInsert the index of the save you want to load.\nInsert 0 to create a new population.\n")
        index = int(input())
        if index == 0:
            sleep(0.7)
            population_load = Population()
            print("New population created.")
        else:
            nameLoad = files[index - 1]
            population_load = pickleLoad(nameLoad)
            sleep(0.7)
            print("\nPopulation loaded from " + nameLoad)
    else:
        print("No population saves found. A new population will be created.")
        sleep(0.5)
        population_load = Population()
        print("New population created.")
    sleep(0.3)
    return population_load

def tickUpdate():
    bul.update()
    bul2.update()
    player1.update()
    player2.update()
    
def myuptest():
    i = 0
    while (i < 100):
        tickUpdate()
        time.sleep(0.01)
        i += 1

def getEnemies():
    shuffle(population.genomas)
    playersVs = []
    i = 0
    while i < (genomaN / 2):
        temp_array = []
        temp_array.append(population.genomas[2 * i])
        temp_arrey.append(population.genomas[2 * i + 1])
        playerVs.append(temp_arrey)
    return playerVs

def getOutput(player, inputs):
    outputs = []
    i = 0
    for node in player.nodes:
        temp_output = 0
        for k in node.ks:
            temp_output += (k * inputs[i])
        i += 1
        outputs.append(temp_output)
    return outputs

    
def playPlayer(): 
    if player2.angle > 360:
        player2.angle = player2.angle - 360
    if player2.angle < 0:
        player2.angle = player2.angle + 360
    if (player1.X - player2.X) != 0:
        if abs(tan(radians(player2.angle))) - (abs(player2.Y - player1.Y)/(abs(player2.X-player1.X))) < 0:
            player2.rotate(1)
        else:
            player2.rotate(-1)
        player2.shoot()
    else:
        player2.shoot()
    """if (sqrt((player1.X - bul2.MygetX())**2 + (player1.Y - bul2.MygetY())**2))>40:
        player2.move()"""

population = loadPopulation()
nameSave = str(input("Insert the name you want to use for your save.\n")) + ".pkl"
window = GraphWin("CalogeroXVII", 1280, 720)
print("Window opened.")
sleep(0.6)
player1 = Player(0, 500, 300, "blue")
player2 = Player(0, 50, 650, "yellow")
print("Created players.")
inputArr = [0,0,0,0,0,0,0,0]

def playMatch(enemy):
    print("Match started.")
    time = 0
    while time < 10:
        inputArr[0] = int(player1.X) #X del genoma
        inputArr[1] = int(player1.Y) #Y del genoma
        inputArr[2] = int(player1.angle) #angolo del genoma
        inputArr[3] = 1
        if (player1.X - player2.X) != 0: #angolo a cui vede il player
            inputArr[4] = atan((player1.Y - player2.Y)/(player1.X - player2.X))
        else:
            inputArr[4] = 0
        if(bul2.MygetX() - player1.X) != 0: #angolo a cui vede il proiettile
            inputArr[5] = atan((bul2.MygetY() - player1.Y)/(bul2.MygetX() - player1.X))
        else:
            inputArr[5] = 0
        inputArr[6] = int(sqrt((player1.X - bul2.MygetX())**2 + (player1.Y - bul2.MygetY())**2)) #distanza proiettile
        inputArr[7] = int(sqrt((player1.X - player2.X)**2 + (player1.Y - player2.Y)**2)) #distanza player
        elaboraOutput(getOutput(enemy, inputArr))
        playPlayer()
        tickUpdate()
        time += 0.01
        sleep(0.01)
    enemy.fitness = ((5*player2.subiti)-(player1.subiti/player2.shooted)+(10*(player2.subiti ** 1.2/player1.shooted)))
    print("Player fitness = " + str(enemy.fitness))
    print("Match fineshed.")
    player1.X = 500
    player1.Y = 300
    player1.angle = 0
    player1.shooted = 1
    player1.subiti = 1
    player2.X = 50
    player2.Y = 650
    player2.angle = 0
    player2.subiti = 1
    player2.shooted = 1


while True:
    for net in population.genomas:
        playMatch(net)
    population.evolve()
