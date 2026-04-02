import pandas as pd

# Creating DataFrame for 5 states
data = {
    "State": ["Maharashtra", "Gujarat", "Karnataka", "Rajasthan", "Tamil Nadu"],
    "Area": [307713, 196244, 191791, 342239, 130058],  # in sq km
    "Population": [124000000, 68000000, 70000000, 81000000, 78000000]
}

df = pd.DataFrame(data)

# a) Print complete information
def show_all():
    print("\n--- Complete State Information ---")
    print(df)

# b) State with largest area
def largest_area():
    state = df.loc[df['Area'].idxmax()]
    print("\nState with Largest Area:", state['State'])

# c) State with largest population
def largest_population():
    state = df.loc[df['Population'].idxmax()]
    print("\nState with Largest Population:", state['State'])

# d) Calculate population density
def population_density():
    df['Density'] = df['Population'] / df['Area']
    print("\n--- Population Density ---")
    print(df[['State', 'Density']])

# e) State with highest density
def highest_density():
    if 'Density' not in df.columns:
        df['Density'] = df['Population'] / df['Area']
    state = df.loc[df['Density'].idxmax()]
    print("\nState with Highest Population Density:", state['State'])

# Menu Driven Program
while True:
    print("\n--- State Data Analysis ---")
    print("1. Show all states")
    print("2. State with largest area")
    print("3. State with largest population")
    print("4. Calculate population density")
    print("5. State with highest density")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        show_all()
    elif choice == '2':
        largest_area()
    elif choice == '3':
        largest_population()
    elif choice == '4':
        population_density()
    elif choice == '5':
        highest_density()
    elif choice == '6':
        print("Exiting...")
        break
    else:
        print("Invalid choice!")