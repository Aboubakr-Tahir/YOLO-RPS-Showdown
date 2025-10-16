# YOLO-RPS-Showdown 🗿📄✂️

A real-time, two-player Rock-Paper-Scissors game played using your webcam! This project uses the YOLOv8 object detection model to recognize hand gestures, bringing a classic game to life with computer vision.

![gameplay](https://github.com/user-attachments/assets/ffcb604d-98bf-4ecd-97c8-f54995acb486)

---

## 🚀 Features

- **Real-Time Gesture Recognition**: Uses a custom-trained YOLOv8 model to instantly detect 'Rock', 'Paper', and 'Scissors'.
- **Two-Player Mode**: The screen is split in half for a competitive showdown against a friend.
- **Automatic Scoring**: The game keeps track of the score and declares a winner.
- **Timed Rounds**: Each round has a countdown, adding to the excitement.
- **Simple Interface**: All game information (scores, timer, results) is displayed directly on the video feed using OpenCV.
- **Configurable**: Easily change game parameters like the winning score and round timer directly in the script.

---

## 🛠️ How It Works

The application captures video from the webcam using **OpenCV**. Each frame is passed to a **YOLOv8** model, which has been trained to detect and classify three hand gestures: rock, paper, and scissors.

The screen is logically divided into two halves. The Python script identifies which player's gesture is on which side, determines the round's winner based on the game's rules, updates the score, and manages the game state (playing, cooldown, game over).

---

## 📋 Requirements

- Python 3.8+
- A webcam
- A trained YOLOv8 model file (`best.pt`)

---

## ⚙️ Installation & Setup

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Aboubakr-Tahir/YOLO-RPS-Showdown.git
    cd YOLO-RPS-Showdown
    ```

2.  **Set up a virtual environment (recommended):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required libraries:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Download the trained model:**
    Place your trained YOLOv8 model file (`best.pt`) in the root directory of the project. Since this file is ignored by Git, users will need to provide their own.

---

## ▶️ How to Play

1.  **Run the script:**
    Open your terminal, navigate to the project folder, and run:

    ```bash
    python run_webcam.py
    ```

2.  **Play the Game:**

    - The screen will split into two halves for Player 1 (left) and Player 2 (right).
    - A countdown will start for the round. Show your hand gesture (rock, paper, or scissors) to the camera in your designated area.
    - The game will detect the gestures, declare a winner for the round, and update the score.
    - The first player to reach the `WINNING_SCORE` wins the game!

3.  **Controls:**
    - **`q`**: Press 'q' to quit the game at any time.
    - **`r`**: When the game is over, press 'r' to restart.

---

## 🔧 Configuration

You can easily customize the game by changing the configuration variables at the top of the `run_webcam.py` script:

- `MODEL_PATH`: Path to your `.pt` model file.
- `CLASS_NAMES`: The names of the classes your model predicts.
- `WINNING_SCORE`: How many points are needed to win the game.
- `ROUND_TIMER`: Duration of the countdown for each round (in seconds).
- `ROUND_COOLDOWN`: How long the round result is displayed before the next round starts.

---

## 📄 License

This project is licensed under the MIT License.
