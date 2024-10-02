# steps to install ollama locally and call it from a script
# https://dev.to/emmakodes_/how-to-run-llama-31-locally-in-python-using-ollama-langchain-k8k
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3.1")

proquiet_place = "make mr bean to write a short monologue about the quiet place."
dr_seuss = "Write a Dr. Seuss short story about the movie named a quiet place."
fun_prompt = "I am a lemonade at a local bar. It's a busy night. How would I see the world? Explain my life in one paragraph."
game_rules = "Develop the rules of a game that combines murder apple cider and baby shampoo."
movie_character = ("Write a dialogue of a movie character that is hurt but happy. He is dying but being born, "
                   "he is cold but sweating, he is going to study but already has a PhD. He is coming from a work station. "
                   "He is talking in the mirror. Monologue.")

prompts = [proquiet_place, dr_seuss, fun_prompt, game_rules, movie_character]

if __name__ == '__main__':
    for prompt in prompts:
        response = llm.invoke(prompt)
        print(f"Prompt: {prompt}\nResponse: {response}\n")




#THIS IS THE RESPONSE FROM LLAMA.3.0
# Prompt: make mr bean to write a short monologue about the quiet place.
# Response: (Mr. Bean, dressed in his usual tweed jacket and trousers, stands on stage, looking directly at the audience with a mischievous grin)
# Mr. Bean: (clears throat) Ah, yes... The Quiet Place. A film, you see... (pauses to straighten his tie) about silence. (looks around awkwardly) Mmm-hmmm...
# (Suddenly, he becomes distracted by an imaginary spot on the floor and starts to scrape at it with his foot)
# Mr. Bean: (mumbling to himself) Yes, yes... Silence. A lovely thing. Like a nice cup of tea on a Sunday morning.
# (pauses to take a sip from an invisible teacup) But what's this? ( looks up, startled) Oh no! The monsters have arrived!
# (He frantically grabs his ears and starts to cover them with his hands)
# Mr. Bean: (whispering) Shh... Quietly does it, then. No loud noises, or the beasts will come.
# (peeks around nervously) Just like when I'm trying to steal a biscuit from the jar without making a sound. (smirks) That's some top-class stealth work right there...
# (He puts on an invisible pair of headphones and starts to listen intently)
# Mr. Bean: (whispering, with eyes wide with excitement) Oh, yes! The humans in this film... so brave!
# (pauses to look around awkwardly again) And the way they communicate through hand gestures? Pure magic!
# (starts to mimic some of these gestures, getting them hopelessly wrong)
# (Suddenly, he remembers something and gets a thought bubble above his head)
# Mr. Bean: (excitedly) Oh, I've got it! A way to outsmart those monsters!
# ( pulls out an imaginary pair of noise-cancelling headphones from thin air) Behold! The Mr. Bean Stealth Mode Headphones!
# (puts them on and starts to listen intently again) Ah... bliss!
# (The audience laughs as Mr. Bean, still grinning mischievously, takes a bow)
# Mr. Bean: (winking at the audience) And that's my take on The Quiet Place. A film about silence... and being very, very quiet indeed!
# (chuckles to himself and exits stage)



# THIS IS THE RESPONSE FROM CHAT GPT 3.0
# **Mr. Bean's Monologue on *A Quiet Place***
# ("Well, imagine a world where you can't make a sound... *at all*. No sneezing, no coughing, not even a teeny-weeny little "
#  "fart! You drop something, and BOOM! You're lunch! Now, I don't know about you, but I struggle just staying quiet for ten seconds,"
#  " let alone a whole lifetime. I mean, I once knocked over an entire shelf of beans in a supermarket, and there were no monsters! "
#  "But here, one spoon falls off the table, and the next thing you know, you're being chased by some big, grumpy ear-monster with "
#  "teeth! I think I'd last... about five minutes. Maybe less if I sneeze. Achoo!") *looks terrified at the thought*.





# CPMPARISON BETWEEN THE RESULTS

# GENERAL THOUGHTS
"""
LLAMA > i think llama is more elaborate, mr bean reacting to imaginary objects and mimicking gestures,and imaginary things like headphones eg((He puts on an invisible pair of headphones and starts to listen intently))
GPT > response is shorter and more direct. its written more like a script, more mechanical i would say and more goal oriented with less imaginary things
"""

# MR BEAN PHYSICAL COMEDY
"""
LLAMA 3 > Llama 3: It USES more of Mr. Bean’s signature physical comedy, such as mimicking hand gestures, 
interacting with imaginary objects, and using exaggerated expressions
GPT 3 >  is focused more on verbal humor, referencing a funny situation (like knocking over a shelf of beans),
 but doesn’t incorporate much of Mr. Bean's silent, expressive humor
"""

# ROOM FOR IMPROVEMENT
"""
LLAMA 3 > llama 3  > goes into more details about mr beans interaction with imaginary worlds and things and the details of his play that mr bean actually wants us to see and imagine
GPT 3 >  more focused on the verbs and verbal humor, but doesn’t capture the essence of Mr. Bean’s physical comedy as well
"""

# POSSIBLE FIXED
"""
WHEN PROMPTIN I can explicitly focus more on the silence aspect of mr bean stories, i can explicitly prompt for more physical comedy and interaction with imaginary objects

FOR EXAMPLE THIS IS A BETTER VERSION OF THE PROMPT:
"Write a monologue for Mr. Bean about 'A Quiet Place.' Include his signature physical humor, 
miming, and silent reactions, and ensure he interacts with imaginary objects as he often does on stage. 
Make the humor action-driven, with minimal dialogue."
"""

# POSSIBLE FIXED

"""
i can guide the model to generate a more elaborate scenario with physical props and exaggerated facial expressions 
by explicitly requesting these elements in the prompt.

FOR EXAMPLE TELLING THE MODEL TO DO THIS AFTER IT GENERATED THE INITAL RESPONSE

"Make sure the monologue includes funny and exaggerated reactions, 
like Mr. Bean’s classic use of facial expressions and body language to communicate humor."
"""

# POSSIBLE FIXED
"""
i could also guide the model to provide a more immersive scene, making sure the environment and objects around Mr. Bean are central to the humor

FOR EXAMPLE I COULD TELL THE MODEL EXPLICITLY TO DO THIS AFTER IT GENERATED THE INITAL RESPONSE

 "Write a monologue where Mr. Bean uses imaginary objects and communicates with his environment, 
 reacting to silent threats from 'A Quiet Place.' Emphasize his use of body language and comical props."
"""

# IN CONCLUSION

"""
Llama 3 provided a response that shows  Mr. Bean’s physical humor and enviroment scene-building better, but it could 
still benefit from clearer prompt instructions to avoid being overly descriptive

ChatGPT could improve by incorporating more physical actions and mimicking the exaggerated silent comedy of Mr. Bean.
 Mr. Bean is famous for. PROMPT ENGINNERING COULD HELP DEFINE THE RESPONSE BETTER AND BALANCE BETWEEN VERBAL AND PHYSICAL HUMOR
"""
