import time
import random
import datetime
from src.niche_explorer import NicheExplorer
from src.market_research import MarketResearcher
from src.silo_manager import SiloManager
from src.content_generator import ContentGenerator
from src.wordpress_service import WordpressService
from src.database import Database
from src.risk_manager import RiskManager

def main():
    print("=== ARGA: Autonomous Revenue-Generating Agent Starting ===")
    print("[Mode] Phase 4: INFINITE DAEMON (Continuous Operation)")
    
    # Initialize Modules
    db = Database()
    risk_mgr = RiskManager()
    strategist = NicheExplorer() # The "CEO"
    researcher = MarketResearcher()
    silo_mgr = SiloManager()
    generator = ContentGenerator()
    wp_service = WordpressService()

    while True:
        try:
            with open("run_debug.log", "a") as f: # Append mode for continuous log
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"\n[{timestamp}] Waking up...\n")
                
                # 1. RISK CHECK
                can_run, reason = risk_mgr.can_publish()
                if not can_run:
                    print(f"[{timestamp}] Strategy Pause: {reason}")
                    f.write(f"[{timestamp}] PAUSED: {reason}\n")
                    # Sleep for 1 hour before checking again
                    time.sleep(3600) 
                    continue

                # 2. Strategy Phase
                print("\n--- 0. Strategy Phase: Identifying High-Value Targets ---")
                f.write("asking AI Strategist for keywords...\n")
                target_seeds = strategist.generate_profitable_seeds(count=3)
                
                # 3. Execution Cycle
                articles_published_this_cycle = 0
                
                for seed in target_seeds:
                    f.write(f"\n--- Researching Niche: {seed} ---\n")
                    print(f"\n--- Researching Niche: {seed} ---")
                    
                    silo_name = seed.title() 
                    
                    # Find Opportunities
                    opportunities = researcher.find_blue_ocean_topics(seed)
                    
                    if not opportunities:
                        print(f"[INFO] No topics found for '{seed}'. Moving to next.")
                        continue
                        
                    # Take the BEST one
                    best_topic = sorted(opportunities, key=lambda x: x['score'])[0]
                    topic_text = best_topic['topic']
                    print(f"\n[!] Selected Top Candidate: '{topic_text}' (Score: {best_topic['score']})")

                    # Silo
                    cat_id = silo_mgr.get_or_create_silo(silo_name)
                    if not cat_id:
                        continue
                        
                    # Content
                    db.add_topic(topic_text, silo_name, best_topic['score'])
                    html_content = generator.generate_article(topic_text, silo_name)
                    
                    if not html_content:
                        continue
                    
                    # Publish
                    post_response = wp_service.publish_post(
                        title=topic_text,
                        content=html_content,
                        category_ids=[cat_id],
                        status="publish" 
                    )
                    
                    if post_response:
                        post_link = post_response.get('link', 'Unknown Link')
                        print(f"[SUCCESS] Published Live! URL: {post_link}")
                        f.write(f"PUBLISHED: {post_link}\n")
                        articles_published_this_cycle += 1
                        
                        # Stop after 1 successful publish per wakeup to spread them out
                        # Humans don't write 3 articles in 1 second.
                        break 
                
                # 4. Sleep Cycle
                # Sleep for 4-8 hours (randomized) to look organic
                sleep_seconds = random.randint(4 * 3600, 8 * 3600) 
                wake_up_time = datetime.datetime.now() + datetime.timedelta(seconds=sleep_seconds)
                
                print(f"\n[zzz] Going to sleep. Next scan at: {wake_up_time.strftime('%H:%M')}")
                f.write(f"SLEEPING until {wake_up_time}\n")
                
                # Flush log
                f.flush()
                
            time.sleep(sleep_seconds)

        except Exception as e:
            print(f"[CRITICAL ERROR] Crash prevented: {e}")
            with open("crash.log", "a") as err_f:
                err_f.write(f"{datetime.datetime.now()} - {e}\n")
            # Wait 10 mins before restart
            time.sleep(600)
