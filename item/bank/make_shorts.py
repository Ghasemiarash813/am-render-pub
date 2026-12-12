"""5 vertical clip Shorts from Vimanas-vs-UAP-Files.mp4 via bank/cloud/shorts_lib.py. usage: python3 make_shorts.py [n ...]"""
import sys, os; E = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(E, '..', 'cloud')); import shorts_lib as L
CLIPS = {
 1: dict(shots=[20, 21, 24, 26], hook="AN ANCIENT FLIGHT MANUAL?", title="The 'ancient' Indian flight manual was dictated in 1918 #Shorts"),
 2: dict(shots=[32, 36, 37, 39], hook="ENGINEERS TESTED IT", title="Engineers tested India's 'ancient aircraft'. Verdict: impossible #Shorts"),
 3: dict(shots=[8, 9, 10, 12], hook="RAMA'S FLIGHT LOG?", title="Rama's flight over Lanka: an ancient pilot's view from the sky? #Shorts"),
 4: dict(shots=[45, 46, 47], hook="UFOs SOLVED AT ONCE", title="The Pentagon's newest UFO report: solved, unsolved, and 'not enough data' #Shorts"),
 5: dict(shots=[41, 42, 43], hook="KONA BLUE", title="Kona Blue: the secret plan to reverse-engineer alien craft #Shorts"),
}
TAGS = "#Vimana #UFO #UAP #AncientAliens #Ramayana"
if __name__ == '__main__':
    for n in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else CLIPS):
        L.build(E, 'Vimanas-vs-UAP-Files.mp4', "Vimanas vs the Pentagon's UFO Files", CLIPS, TAGS, n)
