"""Word database organized by category and difficulty, with clues."""

from typing import Dict, List, Tuple

CATEGORIES: List[str] = [
    "Programming",
    "Technology",
    "Animals",
    "Sports",
    "Countries",
    "General Knowledge",
]

DIFFICULTIES: List[str] = ["easy", "medium", "hard"]

# Mapping: category -> difficulty -> list of (UPPERCASE_WORD, clue)
WORD_BANK: Dict[str, Dict[str, List[Tuple[str, str]]]] = {
    "Programming": {
        "easy": [
            ("PYTHON", "Popular high-level language named after a comedy troupe"),
            ("REACT", "Meta's component-based JavaScript UI library"),
            ("ARRAY", "Ordered collection of elements indexed by position"),
            ("LOOP", "Control structure that repeats a block of code"),
            ("HTML", "Standard markup language for creating web pages"),
            ("JSON", "Lightweight text format for data interchange"),
        ],
        "medium": [
            ("FASTAPI", "Modern, high-performance Python web framework"),
            ("CLOSURE", "Function that remembers variables from its outer scope"),
            ("PROMISE", "JavaScript object representing an eventual async result"),
            ("BOOLEAN", "Data type with only two possible values: true or false"),
            ("BACKEND", "Server-side part of a software application"),
            ("COMPILER", "Program that translates source code into machine code"),
        ],
        "hard": [
            ("POLYMORPHISM", "OOP concept where one interface represents many forms"),
            ("ASYNCHRONOUS", "Execution model allowing non-blocking operations"),
            ("RECURSION", "Technique where a function calls itself"),
            ("ENCAPSULATION", "Bundling data and methods while restricting direct access"),
            ("MIDDLEWARE", "Software layer sitting between request and response"),
            ("TYPESCRIPT", "Strongly typed superset of JavaScript"),
        ],
    },
    "Technology": {
        "easy": [
            ("CLOUD", "On-demand computing resources delivered over the internet"),
            ("ROBOT", "Programmable machine capable of carrying out tasks"),
            ("MOUSE", "Handheld pointing device for computers"),
            ("PIXEL", "Smallest controllable element of a digital image"),
            ("WIFI", "Wireless networking technology using radio waves"),
            ("DRONE", "Unmanned aerial vehicle controlled remotely"),
        ],
        "medium": [
            ("QUANTUM", "Computing paradigm using qubits and superposition"),
            ("FIREWALL", "Network security system monitoring incoming and outgoing traffic"),
            ("DATABASE", "Organized collection of structured electronic information"),
            ("BLUETOOTH", "Short-range wireless standard for exchanging data"),
            ("SILICON", "Semiconductor element at the heart of modern microchips"),
            ("PROCESSOR", "Electronic circuit that executes computer instructions"),
        ],
        "hard": [
            ("BLOCKCHAIN", "Distributed ledger technology recording immutable transactions"),
            ("CRYPTOGRAPHY", "Practice of securing communication with codes and ciphers"),
            ("VIRTUALIZATION", "Creating software-based versions of hardware resources"),
            ("MICROPROCESSOR", "Integrated circuit containing the functions of a CPU"),
            ("NEURALNET", "Machine learning architecture inspired by the human brain"),
            ("CYBERSECURITY", "Practice of protecting systems and networks from digital attacks"),
        ],
    },
    "Animals": {
        "easy": [
            ("TIGER", "Large striped wild cat native to Asia"),
            ("EAGLE", "Large bird of prey with keen eyesight"),
            ("SHARK", "Cartilaginous ocean predator with multiple rows of teeth"),
            ("ZEBRA", "African equine known for black-and-white stripes"),
            ("PANDA", "Black-and-white bear that feeds mainly on bamboo"),
            ("KOALA", "Australian marsupial that lives in eucalyptus trees"),
        ],
        "medium": [
            ("DOLPHIN", "Highly intelligent marine mammal that uses echolocation"),
            ("PENGUIN", "Flightless aquatic bird adapted to cold oceans"),
            ("CHEETAH", "Fastest land animal on Earth"),
            ("GIRAFFE", "Tallest living terrestrial mammal with a long neck"),
            ("OCTOPUS", "Eight-armed marine mollusk with three hearts"),
            ("PANTHER", "Melanistic big cat often associated with stealth"),
        ],
        "hard": [
            ("CHAMELEON", "Reptile famous for changing its skin color"),
            ("PLATYPUS", "Egg-laying mammal with a duck-like bill"),
            ("FLAMINGO", "Wading bird known for standing on one leg"),
            ("CROCODILE", "Large semiaquatic reptile with powerful jaws"),
            ("HIPPOPOTAMUS", "Large semiaquatic African mammal also called a river horse"),
            ("ARMADILLO", "Burrowing mammal covered in leathery armor plates"),
        ],
    },
    "Sports": {
        "easy": [
            ("SOCCER", "Global team sport played with a round ball and feet"),
            ("TENNIS", "Racket sport played across a net on a rectangular court"),
            ("GOLF", "Club-and-ball sport played on a course with holes"),
            ("BOXING", "Combat sport where two fighters throw punches"),
            ("RUGBY", "Contact team sport played with an oval ball"),
            ("CHESS", "Two-player strategy board game with 64 squares"),
        ],
        "medium": [
            ("CRICKET", "Bat-and-ball sport featuring wickets, overs, and centuries"),
            ("BASEBALL", "Bat-and-ball game with nine innings and four bases"),
            ("SWIMMING", "Aquatic sport racing across pool lanes"),
            ("ARCHERY", "Sport of using a bow to shoot arrows at a target"),
            ("CYCLING", "Racing sport using bicycles on road or track"),
            ("FENCING", "Combat sport using swords such as foil and epee"),
        ],
        "hard": [
            ("BADMINTON", "Racket sport played with a feathered shuttlecock"),
            ("BASKETBALL", "Team sport where players score by shooting through a hoop"),
            ("GYMNASTICS", "Sport involving exercises requiring balance, strength, and flexibility"),
            ("VOLLEYBALL", "Team sport where players volley a ball over a high net"),
            ("TRIATHLON", "Endurance race combining swimming, cycling, and running"),
            ("WRESTLING", "Grappling combat sport aiming to pin the opponent"),
        ],
    },
    "Countries": {
        "easy": [
            ("INDIA", "South Asian nation home to the Taj Mahal"),
            ("JAPAN", "East Asian island nation known as the Land of the Rising Sun"),
            ("SPAIN", "Iberian nation famous for flamenco and paella"),
            ("EGYPT", "North African country famous for ancient pyramids"),
            ("ITALY", "European boot-shaped peninsula home to Rome"),
            ("CHILE", "Long, narrow South American country along the Andes"),
        ],
        "medium": [
            ("BRAZIL", "Largest country in South America, home to the Amazon"),
            ("CANADA", "Second-largest country by area, known for maple leaves"),
            ("GERMANY", "Central European country known for engineering and Bavaria"),
            ("MOROCCO", "North African country bordering the Atlantic and Mediterranean"),
            ("ICELAND", "Nordic island nation known for geysers and volcanoes"),
            ("VIETNAM", "Southeast Asian country famous for Ha Long Bay"),
        ],
        "hard": [
            ("AUSTRALIA", "Country and continent home to the Great Barrier Reef"),
            ("SWITZERLAND", "Alpine European country famous for neutrality and watches"),
            ("ARGENTINA", "South American nation known for tango and Patagonia"),
            ("PORTUGAL", "Westernmost country of mainland Europe"),
            ("INDONESIA", "Southeast Asian archipelago of over 17,000 islands"),
            ("SINGAPORE", "Island city-state at the southern tip of the Malay Peninsula"),
        ],
    },
    "General Knowledge": {
        "easy": [
            ("OCEAN", "Vast body of saltwater covering most of Earth"),
            ("MUSIC", "Art form combining vocal or instrumental sounds"),
            ("EARTH", "Third planet from the Sun"),
            ("CLOCK", "Instrument used to measure and display time"),
            ("SOLAR", "Relating to energy or light from the Sun"),
            ("NOVEL", "Long fictional narrative written in prose"),
        ],
        "medium": [
            ("GRAVITY", "Fundamental force attracting objects with mass"),
            ("COMPASS", "Navigation instrument showing cardinal directions"),
            ("PYRAMID", "Monumental structure with triangular sides"),
            ("VOLCANO", "Rupture in Earth's crust that erupts lava and ash"),
            ("ECLIPSE", "Astronomical event where one celestial body shadows another"),
            ("HORIZON", "Apparent line where Earth's surface meets the sky"),
        ],
        "hard": [
            ("CONSTELLATION", "Group of stars forming a recognizable pattern in the sky"),
            ("ARCHIPELAGO", "Chain or cluster of islands in a body of water"),
            ("RENAISSANCE", "European cultural rebirth spanning the 14th to 17th centuries"),
            ("PHOTOSYNTHESIS", "Process plants use to convert sunlight into chemical energy"),
            ("EQUINOX", "Time of year when day and night are nearly equal in length"),
            ("LABYRINTH", "Intricate, confusing network of winding passages"),
        ],
    },
}
