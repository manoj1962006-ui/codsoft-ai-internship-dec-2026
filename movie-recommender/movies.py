# movies.py — Built-in dataset for the CodSoft AI Internship Task 3:
# Content-Based Movie Recommendation System
# By Manoj Kumar K
#
# Each movie has a title, genre(s), keywords and a short description.
# The recommender builds one text document per movie from these fields
# (genres are repeated so they weigh more heavily) and compares movies
# with TF-IDF + cosine similarity.
#
# 67 well-known movies — Hollywood, Bollywood and Kannada cinema —
# so the recommender has a rich dataset to learn similarities from.

MOVIES = [
    {
        "title": "Inception",
        "genres": ["Sci-Fi", "Action", "Thriller"],
        "keywords": ["dreams", "heist", "subconscious", "mind", "reality"],
        "description": "A thief who steals secrets from dreams is offered one last job: plant an idea inside a target's mind.",
    },
    {
        "title": "Interstellar",
        "genres": ["Sci-Fi", "Adventure", "Drama"],
        "keywords": ["space", "time", "wormhole", "astronaut", "future"],
        "description": "Explorers travel through a wormhole in space to find a new home for humanity as Earth dies.",
    },
    {
        "title": "The Matrix",
        "genres": ["Sci-Fi", "Action"],
        "keywords": ["simulation", "reality", "hacker", "artificial intelligence", "rebellion"],
        "description": "A hacker discovers the world he lives in is a simulation controlled by machines and joins a rebellion.",
    },
    {
        "title": "The Dark Knight",
        "genres": ["Action", "Crime", "Drama"],
        "keywords": ["batman", "joker", "gotham", "vigilante", "chaos"],
        "description": "Batman faces the Joker, a criminal who plunges Gotham into chaos and tests the hero's limits.",
    },
    {
        "title": "The Dark Knight Rises",
        "genres": ["Action", "Crime", "Drama"],
        "keywords": ["batman", "bane", "gotham", "vigilante", "revolution"],
        "description": "Batman returns after eight years in hiding to save Gotham from the mercenary Bane.",
    },
    {
        "title": "Avengers: Endgame",
        "genres": ["Action", "Adventure", "Sci-Fi"],
        "keywords": ["superhero", "marvel", "time travel", "thanos", "team"],
        "description": "The Avengers assemble one last time to undo Thanos's snap and restore the universe.",
    },
    {
        "title": "Iron Man",
        "genres": ["Action", "Adventure", "Sci-Fi"],
        "keywords": ["superhero", "marvel", "technology", "armor", "genius"],
        "description": "A genius inventor builds a powered suit of armor and becomes the superhero Iron Man.",
    },
    {
        "title": "Titanic",
        "genres": ["Drama", "Romance"],
        "keywords": ["ship", "love", "tragedy", "ocean", "1912"],
        "description": "A poor artist and an engaged aristocrat fall in love aboard the ill-fated RMS Titanic.",
    },
    {
        "title": "The Notebook",
        "genres": ["Drama", "Romance"],
        "keywords": ["love", "summer", "letters", "memory", "separation"],
        "description": "A young couple's summer love is tested by class, war and time, told through letters and memory.",
    },
    {
        "title": "La La Land",
        "genres": ["Drama", "Romance", "Musical"],
        "keywords": ["love", "music", "hollywood", "dreams", "jazz"],
        "description": "An aspiring actress and a jazz musician chase their dreams in Los Angeles and fall in love.",
    },
    {
        "title": "The Shawshank Redemption",
        "genres": ["Drama", "Crime"],
        "keywords": ["prison", "hope", "friendship", "escape", "innocence"],
        "description": "A banker sentenced to life in prison finds hope and friendship over decades behind bars.",
    },
    {
        "title": "Forrest Gump",
        "genres": ["Drama", "Romance"],
        "keywords": ["life", "history", "love", "innocence", "america"],
        "description": "A kind-hearted man with a low IQ unwittingly shapes decades of American history.",
    },
    {
        "title": "The Godfather",
        "genres": ["Crime", "Drama"],
        "keywords": ["mafia", "family", "power", "crime", "corleone"],
        "description": "The aging head of a crime family transfers power to his reluctant youngest son.",
    },
    {
        "title": "Pulp Fiction",
        "genres": ["Crime", "Drama"],
        "keywords": ["mafia", "hitman", "nonlinear", "violence", "dialogue"],
        "description": "The lives of two hitmen, a boxer and a gangster's wife intertwine in a tale of crime and redemption.",
    },
    {
        "title": "Joker",
        "genres": ["Crime", "Drama", "Thriller"],
        "keywords": ["joker", "gotham", "mental illness", "society", "chaos"],
        "description": "A failed comedian's descent into madness turns him into the criminal Joker in Gotham City.",
    },
    {
        "title": "Parasite",
        "genres": ["Thriller", "Drama"],
        "keywords": ["class", "family", "deception", "wealth", "poverty"],
        "description": "A poor family schemes its way into the home of a wealthy family, with dark consequences.",
    },
    {
        "title": "Get Out",
        "genres": ["Horror", "Thriller", "Mystery"],
        "keywords": ["horror", "hypnosis", "race", "secrets", "weekend"],
        "description": "A young man visits his girlfriend's parents for the weekend and uncovers a terrifying secret.",
    },
    {
        "title": "The Conjuring",
        "genres": ["Horror", "Thriller", "Mystery"],
        "keywords": ["haunted", "ghost", "demon", "paranormal", "family"],
        "description": "Paranormal investigators help a family terrorised by a dark presence in their farmhouse.",
    },
    {
        "title": "Toy Story",
        "genres": ["Animation", "Family", "Comedy"],
        "keywords": ["toys", "friendship", "adventure", "pixar", "childhood"],
        "description": "Woody the cowboy and Buzz Lightyear learn to be friends when their owner gets a new toy.",
    },
    {
        "title": "Finding Nemo",
        "genres": ["Animation", "Family", "Adventure"],
        "keywords": ["fish", "ocean", "father", "search", "pixar"],
        "description": "A clownfish crosses the ocean to rescue his son Nemo, who was taken by a diver.",
    },
    {
        "title": "Shrek",
        "genres": ["Animation", "Family", "Comedy"],
        "keywords": ["ogre", "fairy tale", "friendship", "princess", "adventure"],
        "description": "An ogre sets out to rescue a princess so he can get his swamp back, with a talkative donkey.",
    },
    {
        "title": "The Lion King",
        "genres": ["Animation", "Family", "Drama"],
        "keywords": ["lion", "pride", "betrayal", "africa", "coming of age"],
        "description": "Exiled lion cub Simba must embrace his destiny and reclaim his kingdom from his uncle Scar.",
    },
    {
        "title": "Harry Potter and the Sorcerer's Stone",
        "genres": ["Fantasy", "Adventure", "Family"],
        "keywords": ["magic", "wizard", "school", "friendship", "hogwarts"],
        "description": "A boy discovers he is a wizard and begins his first year at Hogwarts School of Witchcraft.",
    },
    {
        "title": "The Lord of the Rings: The Fellowship of the Ring",
        "genres": ["Fantasy", "Adventure", "Action"],
        "keywords": ["magic", "ring", "quest", "fellowship", "middle earth"],
        "description": "A hobbit and his companions set out to destroy the One Ring before the Dark Lord reclaims it.",
    },
    {
        "title": "John Wick",
        "genres": ["Action", "Thriller", "Crime"],
        "keywords": ["assassin", "revenge", "gun", "underworld", "dog"],
        "description": "A retired hitman returns to the underworld to avenge the death of his dog and the theft of his car.",
    },
    {
        "title": "Mad Max: Fury Road",
        "genres": ["Action", "Adventure", "Sci-Fi"],
        "keywords": ["post-apocalyptic", "desert", "chase", "survival", "rebellion"],
        "description": "In a desert wasteland, Max and Furiosa flee a tyrant who controls the water.",
    },
    {
        "title": "Dangal",
        "genres": ["Drama", "Sport", "Biography"],
        "keywords": ["wrestling", "father", "daughters", "india", "inspiration"],
        "description": "A former wrestler trains his daughters to become world-class wrestlers against all odds.",
    },
    {
        "title": "3 Idiots",
        "genres": ["Drama", "Comedy"],
        "keywords": ["college", "friendship", "education", "india", "dreams"],
        "description": "Two friends search for their missing college friend and relive their days at engineering college.",
    },
    # ---- More Hollywood classics --------------------------------------
    {
        "title": "Fight Club",
        "genres": ["Drama", "Thriller"],
        "keywords": ["insomnia", "narrator", "tyler durden", "underground", "identity"],
        "description": "An insomniac office worker and a soap salesman build an underground fight club that grows into something dangerous.",
    },
    {
        "title": "The Prestige",
        "genres": ["Drama", "Mystery", "Thriller"],
        "keywords": ["magic", "rivalry", "illusion", "obsession", "sacrifice"],
        "description": "Two rival stage magicians in Victorian London descend into obsession trying to outdo each other's greatest trick.",
    },
    {
        "title": "Memento",
        "genres": ["Mystery", "Thriller"],
        "keywords": ["memory", "revenge", "nonlinear", "tattoos", "investigation"],
        "description": "A man with short-term memory loss uses tattoos and photographs to hunt his wife's killer.",
    },
    {
        "title": "Whiplash",
        "genres": ["Drama", "Music"],
        "keywords": ["jazz", "drums", "teacher", "obsession", "ambition"],
        "description": "A young jazz drummer endures a brutal teacher's methods in pursuit of greatness.",
    },
    {
        "title": "Gladiator",
        "genres": ["Action", "Adventure", "Drama"],
        "keywords": ["rome", "gladiator", "revenge", "emperor", "arena"],
        "description": "A betrayed Roman general fights his way through the gladiator arena to take revenge on the corrupt emperor.",
    },
    {
        "title": "The Social Network",
        "genres": ["Drama", "Biography"],
        "keywords": ["facebook", "harvard", "lawsuit", "friendship", "startup"],
        "description": "The story of how Mark Zuckerberg created Facebook and the lawsuits and broken friendships that followed.",
    },
    {
        "title": "The Wolf of Wall Street",
        "genres": ["Biography", "Comedy", "Crime"],
        "keywords": ["stockbroker", "fraud", "excess", "wealth", "wall street"],
        "description": "A New York stockbroker rises to fortune through fraud and lives a life of wild excess before the fall.",
    },
    {
        "title": "Goodfellas",
        "genres": ["Crime", "Drama", "Biography"],
        "keywords": ["mafia", "gangster", "rise", "fall", "new york"],
        "description": "The true story of Henry Hill's rise and fall inside the New York mafia.",
    },
    {
        "title": "The Departed",
        "genres": ["Crime", "Drama", "Thriller"],
        "keywords": ["undercover", "mole", "police", "boston", "betrayal"],
        "description": "An undercover cop and a police mole hunt each other through Boston's criminal underworld.",
    },
    {
        "title": "Django Unchained",
        "genres": ["Drama", "Western"],
        "keywords": ["slavery", "bounty hunter", "revenge", "rescue", "freedom"],
        "description": "A freed slave teams up with a bounty hunter to rescue his wife from a brutal plantation owner.",
    },
    {
        "title": "The Silence of the Lambs",
        "genres": ["Crime", "Horror", "Thriller"],
        "keywords": ["fbi", "serial killer", "hannibal", "investigation", "cannibal"],
        "description": "An FBI trainee seeks the help of imprisoned killer Hannibal Lecter to catch another serial killer.",
    },
    {
        "title": "Braveheart",
        "genres": ["Biography", "Drama", "History"],
        "keywords": ["scotland", "freedom", "war", "rebellion", "william wallace"],
        "description": "Scottish warrior William Wallace leads a rebellion against English rule in the fight for freedom.",
    },
    {
        "title": "Terminator 2: Judgment Day",
        "genres": ["Action", "Sci-Fi"],
        "keywords": ["cyborg", "time travel", "future", "robot", "protection"],
        "description": "A reprogrammed Terminator protects a young John Connor from a more advanced killing machine sent from the future.",
    },
    {
        "title": "Back to the Future",
        "genres": ["Adventure", "Comedy", "Sci-Fi"],
        "keywords": ["time travel", "delorean", "1985", "teenager", "paradox"],
        "description": "Teenager Marty McFly is accidentally sent 30 years into the past in a time-travelling DeLorean.",
    },
    {
        "title": "Jurassic Park",
        "genres": ["Adventure", "Sci-Fi"],
        "keywords": ["dinosaurs", "island", "park", "chaos", "science"],
        "description": "A theme park of cloned dinosaurs breaks loose, turning a preview tour into a fight for survival.",
    },
    {
        "title": "Star Wars: A New Hope",
        "genres": ["Action", "Adventure", "Fantasy"],
        "keywords": ["space", "jedi", "rebellion", "force", "empire"],
        "description": "A farm boy joins a rebellion against the Galactic Empire and learns the ways of the Force.",
    },
    {
        "title": "The Avengers",
        "genres": ["Action", "Adventure", "Sci-Fi"],
        "keywords": ["superhero", "marvel", "team", "new york", "loki"],
        "description": "Earth's mightiest heroes assemble to stop Loki and his alien army from conquering the world.",
    },
    {
        "title": "Guardians of the Galaxy",
        "genres": ["Action", "Adventure", "Comedy"],
        "keywords": ["space", "marvel", "misfits", "music", "team"],
        "description": "A band of space misfits must stop a fanatic from destroying the galaxy — with a great mixtape.",
    },
    {
        "title": "Black Panther",
        "genres": ["Action", "Adventure", "Sci-Fi"],
        "keywords": ["marvel", "wakanda", "king", "vibranium", "africa"],
        "description": "T'Challa returns to Wakanda as king and must defend his nation from enemies old and new.",
    },
    {
        "title": "Spider-Man: Into the Spider-Verse",
        "genres": ["Animation", "Action", "Adventure"],
        "keywords": ["spider-man", "multiverse", "miles morales", "superhero", "comic"],
        "description": "Teenager Miles Morales becomes Spider-Man and meets other Spider-heroes from across the multiverse.",
    },
    {
        "title": "Coco",
        "genres": ["Animation", "Family", "Fantasy"],
        "keywords": ["music", "mexico", "family", "dia de muertos", "guitar"],
        "description": "Aspiring musician Miguel travels to the Land of the Dead to unlock his family's history and follow his dream.",
    },
    {
        "title": "Up",
        "genres": ["Animation", "Adventure", "Family"],
        "keywords": ["balloons", "house", "adventure", "widower", "friendship"],
        "description": "A widower ties thousands of balloons to his house and floats away to Paradise Falls with an unexpected young stowaway.",
    },
    {
        "title": "Inside Out",
        "genres": ["Animation", "Family", "Comedy"],
        "keywords": ["emotions", "mind", "growing up", "joy", "sadness"],
        "description": "The emotions inside a young girl's head struggle to guide her through a move to a new city.",
    },
    {
        "title": "Frozen",
        "genres": ["Animation", "Family", "Fantasy"],
        "keywords": ["sisters", "ice", "magic", "snow", "love"],
        "description": "Princess Elsa's icy powers trap her kingdom in eternal winter until her sister Anna sets out to save her.",
    },
    {
        "title": "Ratatouille",
        "genres": ["Animation", "Comedy", "Family"],
        "keywords": ["rat", "chef", "paris", "cooking", "dreams"],
        "description": "A rat who dreams of cooking teams up with a hapless kitchen worker in a top Paris restaurant.",
    },
    {
        "title": "WALL-E",
        "genres": ["Animation", "Family", "Sci-Fi"],
        "keywords": ["robot", "earth", "future", "love", "space"],
        "description": "A lonely waste-collecting robot on a ruined Earth falls in love and follows a sleek probe into space.",
    },
    {
        "title": "Spirited Away",
        "genres": ["Animation", "Family", "Fantasy"],
        "keywords": ["spirits", "bathhouse", "magic", "girl", "adventure"],
        "description": "A young girl must work in a bathhouse for spirits to free her transformed parents and return home.",
    },
    # ---- Indian cinema --------------------------------------------------
    {
        "title": "RRR",
        "genres": ["Action", "Drama"],
        "keywords": ["india", "revolution", "friendship", "british raj", "1920s"],
        "description": "Two revolutionaries forge an unlikely friendship as they fight British colonial rule in 1920s India.",
    },
    {
        "title": "Baahubali: The Beginning",
        "genres": ["Action", "Adventure", "Drama"],
        "keywords": ["india", "kingdom", "warrior", "betrayal", "epic"],
        "description": "A young man raised in a village discovers he is the heir to the throne of the kingdom of Mahishmati.",
    },
    {
        "title": "KGF: Chapter 2",
        "genres": ["Action", "Crime", "Drama"],
        "keywords": ["gold", "mines", "gangster", "power", "india"],
        "description": "Rocky, now the overlord of the Kolar Gold Fields, defends his empire against rivals and the government.",
    },
    {
        "title": "Kantara",
        "genres": ["Action", "Adventure", "Thriller"],
        "keywords": ["karnataka", "folklore", "forest", "deity", "tradition"],
        "description": "A village in coastal Karnataka clashes with forest officers over sacred land, awakening an ancient deity's fury.",
    },
    {
        "title": "777 Charlie",
        "genres": ["Adventure", "Drama", "Comedy"],
        "keywords": ["dog", "man", "journey", "karnataka", "friendship"],
        "description": "A lonely man finds purpose when a stray dog named Charlie enters his life and changes everything.",
    },
    {
        "title": "Lagaan",
        "genres": ["Drama", "Musical", "Sport"],
        "keywords": ["india", "cricket", "british raj", "village", "tax"],
        "description": "Villagers in 1893 India challenge their British rulers to a game of cricket to escape a crushing tax.",
    },
    {
        "title": "PK",
        "genres": ["Comedy", "Drama", "Sci-Fi"],
        "keywords": ["alien", "religion", "satire", "india", "love"],
        "description": "An alien stranded on Earth questions human religion and customs while searching for his lost device.",
    },
    {
        "title": "Taare Zameen Par",
        "genres": ["Drama", "Family"],
        "keywords": ["dyslexia", "child", "teacher", "art", "school"],
        "description": "A dyslexic boy who struggles at school finds a teacher who helps him discover his gift for art.",
    },
    {
        "title": "Andhadhun",
        "genres": ["Crime", "Mystery", "Thriller"],
        "keywords": ["blind", "pianist", "murder", "deception", "twists"],
        "description": "A blind pianist witnesses a murder and gets tangled in a web of lies, blackmail and twists.",
    },
    {
        "title": "Drishyam",
        "genres": ["Crime", "Drama", "Mystery"],
        "keywords": ["family", "murder", "cover-up", "police", "clever"],
        "description": "A father uses his love of films to build an alibi and protect his family after an accidental crime.",
    },
    {
        "title": "Queen",
        "genres": ["Comedy", "Drama"],
        "keywords": ["travel", "independence", "woman", "europe", "self-discovery"],
        "description": "Jilted before her wedding, Rani takes her honeymoon trip to Europe alone and discovers herself.",
    },
    {
        "title": "Zindagi Na Milegi Dobara",
        "genres": ["Comedy", "Drama", "Romance"],
        "keywords": ["friends", "spain", "adventure", "fear", "life"],
        "description": "Three friends on a bachelor trip across Spain face their fears and rediscover what life is about.",
    },
]
