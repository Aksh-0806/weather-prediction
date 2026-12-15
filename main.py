import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "YOUR_API_KEY"

# Main window
root = tk.Tk()
root.title("Weather Information App")
root.geometry("500x600")
root.configure(bg="#E6D5F7")
root.resizable(False, False)

# Colors
BG = "#E6D5F7"
CARD = "#FFFFFF"
PURPLE = "#8E63B6"
DARK = "#4B3563"
LIGHT = "#F4ECFA"

# Heading
title = tk.Label(
    root,
    text="Weather Information",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=DARK
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Check the weather in your city",
    font=("Arial", 11),
    bg=BG,
    fg=DARK
)
subtitle.pack()

# Main card
card = tk.Frame(root, bg=CARD, padx=25, pady=25)
card.pack(padx=30, pady=25, fill="both", expand=True)

# City input
tk.Label(
    card,
    text="Enter City Name",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=DARK
).pack(pady=10)

city_entry = tk.Entry(
    card,
    font=("Arial", 14),
    width=25,
    justify="center",
    bg=LIGHT,
    fg=DARK,
    relief="flat"
)
city_entry.pack(ipady=10, pady=10)


# Weather function
def get_weather():

    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning(
            "Input Error",
            "Please enter a city name!"
        )
        return

    if API_KEY == "YOUR_API_KEY":
        messagebox.showerror(
            "API Error",
            "Please add your OpenWeatherMap API key."
        )
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    search_button.config(state="disabled", text="Loading...")
    root.update_idletasks()

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            messagebox.showerror(
                "City Not Found",
                "Please enter a valid city name."
            )
            return

        response.raise_for_status()

        data = response.json()

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]
        city_name = data["name"]

        city_label.config(text=city_name)
        temp_label.config(
            text=f"{temperature:.1f} °C"
        )
        humidity_label.config(
            text=f"Humidity: {humidity}%"
        )
        condition_label.config(
            text=f"Condition: {condition.title()}"
        )

    except requests.exceptions.Timeout:
        messagebox.showerror(
            "Timeout",
            "Weather request timed out."
        )

    except requests.exceptions.ConnectionError:
        messagebox.showerror(
            "Connection Error",
            "Please check your internet connection."
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "API Error",
            "Unable to fetch weather information."
        )

    except (KeyError, IndexError, TypeError, ValueError):
        messagebox.showerror(
            "Data Error",
            "Incomplete weather information received."
        )

    finally:
        search_button.config(
            state="normal",
            text="Search Weather"
        )


# Search button
search_button = tk.Button(
    card,
    text="Search Weather",
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg="white",
    activebackground=DARK,
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=get_weather
)
search_button.pack(pady=20, ipadx=20, ipady=8)

# Weather result
city_label = tk.Label(
    card,
    text="City Name",
    font=("Arial", 19, "bold"),
    bg=CARD,
    fg=DARK
)
city_label.pack(pady=15)

temp_label = tk.Label(
    card,
    text="-- °C",
    font=("Arial", 32, "bold"),
    bg=CARD,
    fg=PURPLE
)
temp_label.pack(pady=10)

humidity_label = tk.Label(
    card,
    text="Humidity: --",
    font=("Arial", 13),
    bg=CARD,
    fg=DARK
)
humidity_label.pack(pady=10)

condition_label = tk.Label(
    card,
    text="Condition: --",
    font=("Arial", 13),
    bg=CARD,
    fg=DARK
)
condition_label.pack(pady=10)

# Footer
footer = tk.Label(
    root,
    text="Weather App | Python Project",
    font=("Arial", 9),
    bg=BG,
    fg=DARK
)
footer.pack(pady=12)

# Run application
root.mainloop()