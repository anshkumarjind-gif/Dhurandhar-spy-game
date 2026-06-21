import time
import os

class Character:
    def __init__(self, name, role, loyalty, description):
        self.name = name
        self.role = role
        self.loyalty = loyalty  # 'india', 'pakistan', 'neutral'
        self.description = description
        self.trust_level = 0  # -100 to 100

    def __str__(self):
        return f"{self.name} ({self.role})"

class Mission:
    def __init__(self, name, description, target, reward_clues):
        self.name = name
        self.description = description
        self.target = target
        self.reward_clues = reward_clues
        self.completed = False

class DhurandharSpyGame:
    def __init__(self):
        self.player_name = "Hamza"
        self.player_rank = "Agent"
        self.intelligence_level = 0
        self.mission_progress = 0
        self.clues_collected = []
        self.game_over = False
        self.ending_type = None
        
        # Initialize characters
        self.characters = {
            'hamza': Character("Hamza", "Indian Intelligence Agent", "india", 
                             "You are a skilled spy for Indian Intelligence Agency"),
            'major_ikbal': Character("Major Ikbal", "Main Villain & Military Commander", "pakistan",
                                   "Ruthless Pakistani military commander planning a major attack on India"),
            'rehman': Character("Rehman Baloch", "Terrorist Recruiter", "pakistan",
                              "Hardened Pakistani terrorist coordinating recruitment of sleeper agents"),
            'javed': Character("Javed Khannai", "Explosives Expert", "pakistan",
                             "Pakistani explosives specialist involved in bomb-making operations"),
            'uzair': Character("Uzair Baloch", "Information Broker", "pakistan",
                             "Pakistani spy who sells intelligence to multiple organizations"),
        }
        
        self.missions = [
            Mission("Infiltrate Quetta Cell", 
                   "Penetrate Rehman Baloch's terrorist network in Quetta",
                   "rehman", ["Recruitment network details", "Cell locations"]),
            Mission("Uncover Bomb Plot",
                   "Find evidence of Javed Khannai's explosives operation",
                   "javed", ["Bomb blueprint", "Target location"]),
            Mission("Extract Intelligence",
                   "Get classified information from Uzair Baloch",
                   "uzair", ["Pakistan military secrets", "Major Ikbal's operation details"]),
            Mission("Discover Master Plan",
                   "Uncover Major Ikbal's larger conspiracy against India",
                   "major_ikbal", ["Operation codename", "Attack timeline", "All targets revealed"]),
        ]
        
        self.current_mission_index = 0

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        print("\n" + "="*70)
        print("🕵️  DHURANDHAR: INDIAN INTELLIGENCE AGENCY SPY GAME  🕵️")
        print("="*70)

    def print_status(self):
        print(f"\n📊 STATUS: {self.player_rank} {self.player_name}")
        print(f"   Intelligence Level: {self.intelligence_level}/100")
        print(f"   Mission Progress: {self.mission_progress}/4")
        print(f"   Clues Found: {len(self.clues_collected)}")
        if self.clues_collected:
            print(f"   📋 Clues: {', '.join(self.clues_collected)}")

    def slow_print(self, text, delay=0.02):
        """Print text with typewriter effect"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

    def intro(self):
        self.clear_screen()
        self.print_header()
        self.slow_print("\n🎬 LOADING MISSION FILE...\n", delay=0.01)
        time.sleep(1)
        
        intro_text = """
CLASSIFIED BRIEFING - LEVEL 5 CLEARANCE REQUIRED
═══════════════════════════════════════════════════

Agent Hamza, welcome back to headquarters.

We have credible intelligence that MAJOR IKBAL, a high-ranking Pakistani 
military commander, is orchestrating a massive terrorist operation code-named 
"DHURANDHAR" against Indian civilians and infrastructure.

Our sources indicate involvement of:
  🔴 REHMAN BALOCH - Recruiter & Network Coordinator
  🔴 JAVED KHANNAI - Explosives Expert  
  🔴 UZAIR BALOCH - Intelligence Broker

Your mission: Infiltrate their network, gather evidence, and stop Major Ikbal
before the operation reaches its final stage.

You have limited time. Choose your actions carefully.
Intelligence officers are monitoring your progress.

Good luck, Agent Hamza. The nation is counting on you.

═══════════════════════════════════════════════════
        """
        self.slow_print(intro_text, delay=0.01)
        input("\n[Press ENTER to begin mission...]")

    def dialogue_choice(self, npc, options):
        """Display dialogue options and return choice"""
        print(f"\n💬 {npc.name} ({npc.role}):")
        print(f"   \"{npc.description[:80]}...\"\n")
        
        for i, option in enumerate(options, 1):
            print(f"   [{i}] {option['text']}")
        
        while True:
            try:
                choice = int(input("\n   Your choice (1-" + str(len(options)) + "): "))
                if 1 <= choice <= len(options):
                    return options[choice - 1]
            except ValueError:
                pass
            print("   ❌ Invalid choice. Try again.")

    def mission_1_quetta_cell(self):
        """Infiltrate Rehman Baloch's network"""
        print("\n" + "="*70)
        print("MISSION 1: INFILTRATE QUETTA CELL")
        print("="*70)
        
        print("\n📍 You've traveled to Quetta, Pakistan using a fake identity.")
        print("Your contact will meet you at a safe house.\n")
        
        options = [
            {'text': 'Pose as a Pakistani businessman interested in "opportunities"', 
             'outcome': 'gain', 'clue': 'Recruitment network details', 'intel': 25},
            {'text': 'Approach Rehman aggressively, demanding information', 
             'outcome': 'caught', 'clue': None, 'intel': 0},
            {'text': 'Send an asset to infiltrate the network first', 
             'outcome': 'gain', 'clue': 'Cell locations', 'intel': 20},
        ]
        
        choice = self.dialogue_choice(self.characters['rehman'], options)
        
        if choice['outcome'] == 'gain':
            print(f"\n✅ SUCCESS! Rehman Baloch reveals details about recruitment.")
            print(f"   Clue obtained: {choice['clue']}")
            self.clues_collected.append(choice['clue'])
            self.intelligence_level += choice['intel']
            self.mission_progress += 1
            return True
        else:
            print(f"\n❌ ALERT! Your cover is blown!")
            print(f"   You narrowly escape to safe house. Mission progress halted.")
            return False

    def mission_2_bomb_plot(self):
        """Uncover Javed Khannai's explosives operation"""
        print("\n" + "="*70)
        print("MISSION 2: UNCOVER BOMB PLOT")
        print("="*70)
        
        print("\n📍 Intelligence suggests Javed Khannai operates near the Afghan border.")
        print("You've located his explosives factory disguised as a textile mill.\n")
        
        options = [
            {'text': 'Infiltrate the factory as an engineer', 
             'outcome': 'gain', 'clue': 'Bomb blueprint', 'intel': 30},
            {'text': 'Bribe a factory worker for information', 
             'outcome': 'partial', 'clue': 'Target location', 'intel': 15},
            {'text': 'Plant surveillance equipment at entry point', 
             'outcome': 'gain', 'clue': 'Bomb blueprint', 'intel': 25},
        ]
        
        choice = self.dialogue_choice(self.characters['javed'], options)
        
        if choice['outcome'] == 'gain':
            print(f"\n✅ EXCELLENT! You obtain critical bomb-making evidence!")
            print(f"   Clue obtained: {choice['clue']}")
            self.clues_collected.append(choice['clue'])
            self.intelligence_level += choice['intel']
            self.mission_progress += 1
            return True
        elif choice['outcome'] == 'partial':
            print(f"\n⚠️  Partial success. You get limited information.")
            print(f"   Clue obtained: {choice['clue']}")
            self.clues_collected.append(choice['clue'])
            self.intelligence_level += choice['intel']
            self.mission_progress += 1
            return True
        else:
            print(f"\n❌ FAILURE! The operation is compromised.")
            return False

    def mission_3_extract_intel(self):
        """Get classified information from Uzair Baloch"""
        print("\n" + "="*70)
        print("MISSION 3: EXTRACT INTELLIGENCE FROM UZAIR BALOCH")
        print("="*70)
        
        print("\n📍 Uzair Baloch frequents a hotel in Islamabad.")
        print("As an information broker, he has connections everywhere.\n")
        
        options = [
            {'text': 'Appeal to his greed - offer large sum of money', 
             'outcome': 'gain', 'clue': 'Pakistan military secrets', 'intel': 35},
            {'text': 'Blackmail him with compromising information', 
             'outcome': 'risky', 'clue': 'Major Ikbal\'s operation details', 'intel': 40},
            {'text': 'Befriend him and gain his trust over time', 
             'outcome': 'slow', 'clue': 'Both clues', 'intel': 30},
        ]
        
        choice = self.dialogue_choice(self.characters['uzair'], options)
        
        if choice['outcome'] == 'gain':
            print(f"\n✅ SUCCESS! Uzair's greed works in your favor.")
            print(f"   Clue obtained: {choice['clue']}")
            self.clues_collected.append(choice['clue'])
            self.intelligence_level += choice['intel']
            self.mission_progress += 1
            return True
        elif choice['outcome'] == 'risky':
            if self.intelligence_level > 40:
                print(f"\n✅ RISKY BUT EFFECTIVE! Uzair reluctantly cooperates.")
                print(f"   Clue obtained: {choice['clue']}")
                self.clues_collected.append(choice['clue'])
                self.intelligence_level += choice['intel']
                self.mission_progress += 1
                return True
            else:
                print(f"\n❌ BACKFIRE! Uzair alerts Major Ikbal.")
                print(f"   Your cover is compromised. You must act fast!")
                return False
        elif choice['outcome'] == 'slow':
            print(f"\n✅ PATIENCE PAYS OFF! You gain Uzair's confidence.")
            print(f"   Clue obtained: {choice['clue']}")
            self.clues_collected.append(choice['clue'])
            self.intelligence_level += choice['intel']
            self.mission_progress += 1
            return True

    def mission_4_final_confrontation(self):
        """Final mission - Confront Major Ikbal"""
        print("\n" + "="*70)
        print("MISSION 4: DISCOVER MASTER PLAN - CONFRONT MAJOR IKBAL")
        print("="*70)
        
        print(f"\n📍 Using all collected clues, you've traced Major Ikbal to his command center.")
        print(f"   You have {len(self.clues_collected)} pieces of evidence.\n")
        
        if self.intelligence_level >= 80:
            print("⭐ Your intelligence network is STRONG. You're ready for direct confrontation.")
        elif self.intelligence_level >= 50:
            print("⚠️  Your intelligence is MODERATE. The odds are fair.")
        else:
            print("❌ Your intelligence is LIMITED. This will be dangerous.")
        
        options = [
            {'text': 'Confront Major Ikbal with overwhelming evidence', 
             'outcome': 'expose', 'intel_req': 60},
            {'text': 'Destroy his operation before he can act', 
             'outcome': 'destroy', 'intel_req': 70},
            {'text': 'Negotiate his surrender to Indian authorities', 
             'outcome': 'arrest', 'intel_req': 50},
        ]
        
        choice = self.dialogue_choice(self.characters['major_ikbal'], options)
        
        if choice['intel_req'] <= self.intelligence_level:
            print(f"\n✅ MISSION ACCOMPLISHED!")
            if choice['outcome'] == 'expose':
                self.ending_type = 'expose'
                print("\n   You expose Major Ikbal's entire operation to international media.")
                print("   His network collapses. Pakistan is forced to act against him.")
            elif choice['outcome'] == 'destroy':
                self.ending_type = 'destroy'
                print("\n   You orchestrate simultaneous strikes on all operation centers.")
                print("   The terrorist network is completely dismantled.")
            else:
                self.ending_type = 'arrest'
                print("\n   Major Ikbal is captured and extradited to face justice.")
                print("   Intelligence shared with international community.")
            
            self.clues_collected.append("Operation codename: DHURANDHAR STOPPED")
            self.intelligence_level = 100
            self.mission_progress = 4
            return True
        else:
            print(f"\n❌ OPERATION FAILED!")
            print(f"   You lack sufficient evidence. Major Ikbal escapes.")
            print(f"   (Required intelligence: {choice['intel_req']}, You have: {self.intelligence_level})")
            self.ending_type = 'failed'
            return False

    def play_game(self):
        """Main game loop"""
        self.intro()
        
        while not self.game_over:
            self.clear_screen()
            self.print_header()
            self.print_status()
            
            if self.mission_progress == 0:
                if not self.mission_1_quetta_cell():
                    self.ending_type = 'compromise'
                    break
                    
            elif self.mission_progress == 1:
                if not self.mission_2_bomb_plot():
                    self.ending_type = 'compromise'
                    break
                    
            elif self.mission_progress == 2:
                if not self.mission_3_extract_intel():
                    self.ending_type = 'compromise'
                    break
                    
            elif self.mission_progress == 3:
                if not self.mission_4_final_confrontation():
                    break
                    
            if self.mission_progress >= 4:
                break
            
            input("\n[Press ENTER to continue...]")
        
        self.show_ending()

    def show_ending(self):
        """Display game ending based on outcome"""
        self.clear_screen()
        self.print_header()
        
        endings = {
            'expose': """
╔════════════════════════════════════════════════════════════════════════════╗
║                           ENDING: THE EXPOSÉ                              ║
╚════════════════════════════════════════════════════════════════════════════╝

Your classified intelligence files are leaked to international media.
The story of "DHURANDHAR" explodes across headlines worldwide.

Major Ikbal's operation, involving Rehman Baloch, Javed Khannai, and Uzair Baloch,
is exposed to the world. Pakistan's government, facing international pressure,
launches their own investigation.

ENDING: ✅ MISSION SUCCESS - PARTIAL VICTORY
  • Major Ikbal is arrested
  • Terrorist network dismantled
  • Indian civilians saved from imminent attack
  • Your identity remains classified
  
ACHIEVEMENTS UNLOCKED:
  🏆 International Intelligence Hero
  🏆 Dhurandhar Operation Stopped
  🏆 Maximum Clues Collected

The nation honors you in secret. The Dhurandhar threat has been neutralized.
""",
            'destroy': """
╔════════════════════════════════════════════════════════════════════════════╗
║                      ENDING: COMPLETE DESTRUCTION                         ║
╚════════════════════════════════════════════════════════════════════════════╝

Using your intelligence network, you orchestrate simultaneous operations
against all DHURANDHAR cell locations - Quetta, Islamabad, and the Afghan border.

In coordinated strikes with Indian special forces:
  ✅ Rehman Baloch's recruitment network - DESTROYED
  ✅ Javed Khannai's explosives facility - DESTROYED  
  ✅ Uzair Baloch's intelligence operation - DESTROYED
  ✅ Major Ikbal's command center - NEUTRALIZED

ENDING: 🎖️  MISSION SUCCESS - MAXIMUM VICTORY
  • Terrorist operation completely dismantled
  • Zero civilian casualties
  • All key operatives captured
  • Strategic intelligence recovered
  
ACHIEVEMENTS UNLOCKED:
  🏆 Counter-Terrorism Master
  🏆 Operation Dhurandhar - TERMINATED
  🏆 Perfect Mission Score
  🏆 National Decoration Nominee

You are promoted to Senior Intelligence Officer. Your name shall be remembered
in the classified archives of India's greatest intelligence operations.
""",
            'arrest': """
╔════════════════════════════════════════════════════════════════════════════╗
║                      ENDING: THE ARREST                                   ║
╚════════════════════════════════════════════════════════════════════════════╝

Through careful negotiation and overwhelming evidence, you convince Major Ikbal
that surrender is his only option.

He is extradited to Indian authorities and faces trial for terrorism, conspiracy,
and crimes against humanity. Evidence you collected testifies against him:
  • Rehman Baloch's network details
  • Javed Khannai's bomb blueprints
  • Uzair Baloch's classified intelligence
  • Major Ikbal's complete operation plan

ENDING: ✅ MISSION SUCCESS - DIPLOMATIC VICTORY
  • Major Ikbal sentenced to life imprisonment
  • Accomplices face international charges
  • Operation DHURANDHAR permanently stopped
  • Peace maintained without escalation
  
ACHIEVEMENTS UNLOCKED:
  🏆 Master Strategist
  🏆 Diplomatic Excellence
  🏆 International Cooperation

Your work sets a precedent for intelligence cooperation between nations.
""",
            'compromise': """
╔════════════════════════════════════════════════════════════════════════════╗
║                        ENDING: COVER BLOWN                                ║
╚════════════════════════════════════════════════════════════════════════════╝

Your cover is compromised. Major Ikbal discovers your identity.

You barely escape Pakistan with your life. The operation falls apart as 
operatives scatter. While you survived, the mission is incomplete.

The Dhurandhar threat remains active, though reduced.

ENDING: ⚠️  MISSION FAILED - EXTRACTION SUCCESSFUL
  • Your identity exposed globally
  • Operation incomplete
  • Threat partially contained
  • Career implications pending review
  
CONSEQUENCES:
  ❌ Unable to contact informants
  ❌ Reassignment to desk duty
  ❌ International manhunt active against you (by Pakistan)
  
You'll need to undergo extensive retraining and identity reconstruction.
The Dhurandhar operation will require a new team...
""",
            'failed': """
╔════════════════════════════════════════════════════════════════════════════╗
║                        ENDING: OPERATION FAILS                            ║
╚════════════════════════════════════════════════════════════════════════════╝

You lacked sufficient evidence to stop Major Ikbal.

Despite your best efforts, you couldn't gather enough intelligence before
the Dhurandhar operation reached its final stages.

ENDING: ❌ MISSION FAILED - CATASTROPHIC OUTCOME
  • Major Ikbal escapes with plans intact
  • Terrorist network still active
  • Intelligence agency credibility damaged
  • Internal investigation launched
  
The nation remains under threat. Another agent will be assigned to complete
what you could not. The failure haunts your career...

[CLASSIFIED: Mission results to be reviewed by High Command]
"""
        }
        
        print(endings.get(self.ending_type, endings['failed']))
        
        print("\n" + "="*70)
        print("FINAL STATISTICS:")
        print("="*70)
        print(f"Missions Completed: {self.mission_progress}/4")
        print(f"Final Intelligence Level: {self.intelligence_level}/100")
        print(f"Total Clues Collected: {len(self.clues_collected)}")
        print(f"Game Ending: {self.ending_type.upper()}")
        
        input("\n[Press ENTER to exit...]")

if __name__ == "__main__":
    game = DhurandharSpyGame()
    game.play_game()