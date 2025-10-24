def generate_ticket(movie_name, seat_number, show_time):
    # Header and footer lines
    print('*' * 40)
    print('*' + ' ' * 38 + '*')
    
    # Movie details section
    print(f'*{" Movie Ticket ".center(38)}*')
    print('*' + ' ' * 38 + '*')
    print(f'* Movie: {movie_name.center(28)} *')
    print(f'* Seat: {seat_number.center(28)} *')
    print(f'* Time: {show_time.center(28)} *')
    
    # Footer line
    print('*' * 40)

# Example usage
movie_name = "Avengers: Endgame"
seat_number = "A12"
show_time = "7:30 PM"

generate_ticket(movie_name, seat_number, show_time)
