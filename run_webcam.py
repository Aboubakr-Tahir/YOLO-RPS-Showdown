import cv2
import time
from ultralytics import YOLO

# --- Game Configuration ---
# Path to your trained model
MODEL_PATH = r'C:\Users\PC\Desktop\projects\rock-paper-scissors vision model\best.pt' 

# The classes your model knows, in the correct order (0, 1, 2, ...)
CLASS_NAMES = ['Paper', 'Rock', 'Scissors']

# Score to win the game
WINNING_SCORE = 3

# Countdown time for each round in seconds
ROUND_TIMER = 3

# How long to show the round result before starting the next round (in seconds)
ROUND_COOLDOWN = 2
# ---

def determine_winner(player1_move, player2_move):
    """Determines the winner of a rock-paper-scissors round."""
    if player1_move == player2_move:
        return "It's a Tie!"
    elif (player1_move == 'Rock' and player2_move == 'Scissors') or \
         (player1_move == 'Scissors' and player2_move == 'Paper') or \
         (player1_move == 'Paper' and player2_move == 'Rock'):
        return "Player 1 Wins!"
    else:
        return "Player 2 Wins!"

# Load your trained model
try:
    model = YOLO(MODEL_PATH)
except Exception as e:
    print(f"Error loading model: {e}")
    print("Please make sure the path to 'best.pt' is correct.")
    exit()

# Open your webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# Game State Variables
player1_score = 0
player2_score = 0
round_start_time = time.time()
round_end_time = 0
game_state = "PLAYING" # Can be PLAYING, COOLDOWN, GAME_OVER
round_result_text = ""

print("Starting Rock-Paper-Scissors Game... Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    height, width, _ = frame.shape
    mid_line_x = width // 2
    cv2.line(frame, (mid_line_x, 0), (mid_line_x, height), (0, 255, 0), 2)

    player1_move = None
    player2_move = None
    annotated_frame = frame.copy() # Start with a copy to draw on

    if game_state == "PLAYING":
        results = model(frame, verbose=False)
        annotated_frame = results[0].plot()

        for box in results[0].boxes:
            x1, _, x2, _ = box.xyxy[0]
            class_id = int(box.cls[0])
            move_name = CLASS_NAMES[class_id]
            box_center_x = (x1 + x2) / 2

            if box_center_x < mid_line_x:
                player1_move = move_name
            else:
                player2_move = move_name

    # --- Game Logic ---
    elapsed_time = time.time() - round_start_time
    
    if game_state == "PLAYING" and elapsed_time > ROUND_TIMER:
        if player1_move and player2_move:
            round_result_text = determine_winner(player1_move, player2_move)
            if "Player 1 Wins" in round_result_text:
                player1_score += 1
            elif "Player 2 Wins" in round_result_text:
                player2_score += 1
            
            if player1_score == WINNING_SCORE or player2_score == WINNING_SCORE:
                game_state = "GAME_OVER"
            else:
                game_state = "COOLDOWN"
                round_end_time = time.time()
        else:
            round_start_time = time.time()

    # --- Display Information on Screen ---
    cv2.putText(annotated_frame, "Player 1", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    cv2.putText(annotated_frame, "Player 2", (width - 200, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.putText(annotated_frame, f"Score: {player1_score}", (50, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    cv2.putText(annotated_frame, f"Score: {player2_score}", (width - 200, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    if game_state == "PLAYING":
        time_left = max(0, ROUND_TIMER - int(elapsed_time))
        cv2.putText(annotated_frame, f"Time: {time_left}", (mid_line_x - 70, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
    
    elif game_state == "COOLDOWN":
        cv2.putText(annotated_frame, round_result_text, (width // 4, height // 2), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
        if time.time() - round_end_time > ROUND_COOLDOWN:
            round_start_time = time.time()
            game_state = "PLAYING"

    elif game_state == "GAME_OVER":
        winner = "Player 1" if player1_score > player2_score else "Player 2"
        cv2.putText(annotated_frame, f"{winner} Wins the Game!", (width // 4, height // 2 - 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 215, 255), 3)
        cv2.putText(annotated_frame, "Press 'r' to restart.", (width // 4 + 50, height // 2 + 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)

    cv2.imshow("Rock Paper Scissors Game", annotated_frame)

    # Handle key presses
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("r") and game_state == "GAME_OVER":
        player1_score = 0
        player2_score = 0
        round_start_time = time.time()
        game_state = "PLAYING"

cap.release()
cv2.destroyAllWindows()