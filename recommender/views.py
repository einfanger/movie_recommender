from django.shortcuts import render
import random


def home(request):
    return render(request, 'recommender/home.html')


def get_movie_data(movie, genre, mood):
    movie_lower = movie.lower()

    if 'dark knight' in movie_lower or genre == 'action':
        return {
            'title': 'Mad Max: Fury Road',
            'poster': 'recommender/images/mad_max.jpg',
            'description': 'A full-throttle action masterpiece with insane visuals, chaos, and pure adrenaline.',
            'reason': 'You seem to like intense action, huge stakes, and movies that go unbelievably hard.'
        }
    elif 'scream' in movie_lower or genre == 'horror':
        return {
            'title': 'Ready or Not',
            'poster': 'recommender/images/ready_or_not.jpg',
            'description': 'A sharp, funny, bloody horror-thriller with chaos, tension, and a killer final act.',
            'reason': 'You clearly enjoy horror with energy, suspense, and a little twisted fun.'
        }
    elif 'interstellar' in movie_lower or genre == 'sci-fi':
        return {
            'title': 'Blade Runner 2049',
            'poster': 'recommender/images/blade_runner_2049.jpg',
            'description': 'A gorgeous sci-fi epic with huge ideas, emotion, and immaculate vibes.',
            'reason': 'You seem into thoughtful sci-fi that looks amazing and punches you emotionally.'
        }
    elif genre == 'romance' or mood == 'romantic':
        return {
            'title': 'About Time',
            'poster': 'recommender/images/about_time.jpg',
            'description': 'A warm, funny, emotional romance with time travel and a lot of heart.',
            'reason': 'You wanted romance, and this one actually delivers without being lame.'
        }
    elif genre == 'thriller' or mood == 'dark':
        return {
            'title': 'Prisoners',
            'poster': 'recommender/images/prisoners.jpg',
            'description': 'A dark, gripping thriller that builds tension like crazy and sticks with you.',
            'reason': 'You’re clearly in the mood for something intense, heavy, and seriously gripping.'
        }
    elif mood == 'mind-blown':
        return {
            'title': 'Inception',
            'poster': 'recommender/images/inception.jpg',
            'description': 'A dream-layered mind-bender with action, emotion, and peak Nolan nonsense.',
            'reason': 'You wanted your brain scrambled in the best possible way.'
        }
    elif genre == 'comedy' or mood == 'fun':
        return {
            'title': 'Game Night',
            'poster': 'recommender/images/game_night.jpg',
            'description': 'A ridiculously entertaining comedy with clever twists and great energy.',
            'reason': 'You seem like you want something genuinely fun that still has style.'
        }
    elif genre == 'drama' or mood == 'emotional':
        return {
            'title': 'Good Will Hunting',
            'poster': 'recommender/images/good_will_hunting.jpg',
            'description': 'A heartfelt, smart drama with great performances and real emotional weight.',
            'reason': 'You’re in the mood for something human, honest, and actually meaningful.'
        }
    else:
        return {
            'title': 'Back to the Future',
            'poster': 'recommender/images/back_to_the_future.jpg',
            'description': 'An endlessly rewatchable adventure packed with humor, heart, and one of the greatest movie concepts ever.',
            'reason': 'This is the ultimate comfort movie when your vibe is all over the place.'
        }


def result(request):
    if request.method == 'POST':
        movie = request.POST.get('movie', '').strip()
        genre = request.POST.get('genre', '')
        mood = request.POST.get('mood', '')

        if not movie:
            return render(request, 'recommender/result.html', {
                'movie_data': {
                    'title': 'No recommendation yet',
                    'poster': '',
                    'description': 'You need to enter a favorite movie first.',
                    'reason': 'The form needs something to work with.'
                },
                'movie': 'Nothing entered',
                'genre': genre,
                'mood': mood,
            })

        movie_data = get_movie_data(movie, genre, mood)

        return render(request, 'recommender/result.html', {
            'movie_data': movie_data,
            'movie': movie,
            'genre': genre,
            'mood': mood,
        })

    return render(request, 'recommender/home.html')


def random_movie(request):
    random_movies = [
        {
            'title': 'The Dark Knight',
            'poster': 'recommender/images/the_dark_knight.jpg',
            'description': 'A legendary superhero crime epic with Joker chaos and unreal tension.',
            'reason': 'Because sometimes the random button should still have elite taste.'
        },
        {
            'title': 'Back to the Future',
            'poster': 'recommender/images/back_to_the_future.jpg',
            'description': 'Funny, charming, adventurous, and basically impossible not to love.',
            'reason': 'This one is pure movie joy.'
        },
        {
            'title': 'Whiplash',
            'poster': 'recommender/images/whiplash.jpg',
            'description': 'An intense, sweaty, anxiety-powered masterpiece about obsession and greatness.',
            'reason': 'Randomly chosen emotional violence.'
        },
        {
            'title': 'Scream',
            'poster': 'recommender/images/scream.jpg',
            'description': 'A smart, funny, sharp slasher that still totally works.',
            'reason': 'Because horror nights deserve respect.'
        },
        {
            'title': 'Raiders of the Lost Ark',
            'poster': 'recommender/images/raiders.jpg',
            'description': 'The ultimate adventure movie. Nazis, ancient artifacts, incredible action, and one of the coolest heroes ever put on screen.',
            'reason': 'Because sometimes the random button should just send you straight to adventure cinema greatness.'
        },
    ]

    movie_data = random.choice(random_movies)

    return render(request, 'recommender/random_result.html', {
        'movie_data': movie_data
    })