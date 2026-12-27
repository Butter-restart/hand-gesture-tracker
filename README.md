#The almighty gesture thingy 

alrighty so this is juz bare bones of what I call "Hand tracker" just does the basic bs like fist, peace, open palm blah blah...
I'll add more to it or refine it later but for now this is it 

##File breakdown 

Main.py: Webcam loop 
Tracker.py: MediaPipe setup and dot on thy hand 
gestures.py: magik thingy that see's dafaq your hand doin 

##How to run it:

1.Clone ts to your PC:

```bash
git clone [https://github.com/Butter-restart/hand-gesture-tracker.git](https://github.com/Butter-restart/hand-gesture-tracker.git)
cd hand-gesture-tracker
```

2. Setup virt environment:

```bash 
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Run ts:

```bash 
python -m src.main
```

##Oh yea

Few versions of MediaPipe just kills the program cuz of some bullshitery....I tried fixing it in main.py, So technically it should work no problem ..BUT if it doesnt..just run this

```bash 
CPUPROFILE_FREQUENCY=0 python -m src.main
```

##Gestures 

for now theres like 4 outputs you'll get:
-Fist
-Peace
-Open Palm 
-Unknown 
