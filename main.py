import tkinter as tk
from tkinter import ttk, messagebox
import random
from PIL import Image, ImageTk
import os

class DiceGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игровой кубик - Dice Game")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#2c3e50')
        
        # Загрузка изображений кубиков
        self.dice_images = []
        self.load_dice_images()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Переменные для статистики
        self.roll_count = 0
        self.results_history = []
        
    def load_dice_images(self):
        """Загрузка изображений кубиков из папки images"""
        try:
            for i in range(1, 7):
                image_path = f"images/dice{i}.png"
                if os.path.exists(image_path):
                    image = Image.open(image_path)
                    image = image.resize((150, 150), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(image)
                    self.dice_images.append(photo)
                else:
                    # Создание простого изображения если файл не найден
                    self.create_fallback_image(i)
        except Exception as e:
            print(f"Ошибка загрузки изображений: {e}")
            self.create_fallback_images()
    
    def create_fallback_image(self, number):
        """Создание простого изображения кубика"""
        from PIL import Image, ImageDraw, ImageFont
        image = Image.new('RGB', (150, 150), 'white')
        draw = ImageDraw.Draw(image)
        draw.rectangle([10, 10, 140, 140], outline='black', width=3)
        
        # Простой шрифт для отображения числа
        try:
            font = ImageFont.truetype("arial.ttf", 60)
        except:
            font = ImageFont.load_default()
        
        # Рисуем точки как на настоящем кубике
        dot_positions = {
            1: [(75, 75)],
            2: [(50, 50), (100, 100)],
            3: [(50, 50), (75, 75), (100, 100)],
            4: [(50, 50), (100, 50), (50, 100), (100, 100)],
            5: [(50, 50), (100, 50), (75, 75), (50, 100), (100, 100)],
            6: [(50, 50), (100, 50), (50, 75), (100, 75), (50, 100), (100, 100)]
        }
        
        for pos in dot_positions[number]:
            draw.ellipse([pos[0]-15, pos[1]-15, pos[0]+15, pos[1]+15], fill='black')
        
        photo = ImageTk.PhotoImage(image)
        self.dice_images.append(photo)
    
    def create_fallback_images(self):
        """Создание всех простых изображений"""
        for i in range(1, 7):
            self.create_fallback_image(i)
    
    def create_widgets(self):
        """Создание элементов интерфейса"""
        
        # Заголовок
        title_label = tk.Label(
            self.root, 
            text="🎲 Игровой Кубик 🎲", 
            font=('Arial', 24, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # Отображение кубика
        self.dice_label = tk.Label(
            self.root,
            image=self.dice_images[0],
            bg='#2c3e50'
        )
        self.dice_label.pack(pady=20)
        
        # Кнопка броска
        self.roll_button = tk.Button(
            self.root,
            text="Бросить кубик",
            command=self.roll_dice,
            font=('Arial', 16, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=30,
            pady=15,
            borderwidth=0,
            cursor='hand2'
        )
        self.roll_button.pack(pady=20)
        
        # Отображение результата
        self.result_label = tk.Label(
            self.root,
            text="Нажмите 'Бросить кубик' чтобы начать",
            font=('Arial', 18),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        self.result_label.pack(pady=10)
        
        # Статистика
        self.stats_label = tk.Label(
            self.root,
            text="Бросков: 0",
            font=('Arial', 12),
            fg='#bdc3c7',
            bg='#2c3e50'
        )
        self.stats_label.pack(pady=5)
        
        # История бросков
        history_frame = tk.Frame(self.root, bg='#34495e')
        history_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        history_title = tk.Label(
            history_frame,
            text="История бросков:",
            font=('Arial', 14, 'bold'),
            fg='#ecf0f1',
            bg='#34495e'
        )
        history_title.pack()
        
        self.history_text = tk.Text(
            history_frame,
            height=6,
            width=40,
            font=('Arial', 10),
            bg='#2c3e50',
            fg='#ecf0f1',
            state='disabled'
        )
        self.history_text.pack(pady=10, padx=10, fill='both')
        
        # Кнопка сброса статистики
        reset_button = tk.Button(
            history_frame,
            text="Сбросить статистику",
            command=self.reset_stats,
            font=('Arial', 10),
            bg='#95a5a6',
            fg='white',
            padx=10,
            pady=5
        )
        reset_button.pack(pady=5)
    
    def roll_dice(self):
        """Бросок кубика"""
        result = random.randint(1, 6)
        self.roll_count += 1
        self.results_history.append(result)
        
        # Обновление изображения кубика
        self.dice_label.configure(image=self.dice_images[result-1])
        
        # Обновление текста результата
        self.result_label.configure(text=f"Выпало: {result}")
        
        # Обновление статистики
        self.stats_label.configure(text=f"Бросков: {self.roll_count}")
        
        # Добавление в историю
        self.update_history()
        
        # Анимация (мигание)
        self.animate_roll()
    
    def animate_roll(self):
        """Простая анимация броска"""
        original_bg = self.roll_button.cget('bg')
        for i in range(3):
            self.root.after(i * 100, lambda: self.roll_button.configure(bg='#f39c12'))
            self.root.after(i * 100 + 50, lambda: self.roll_button.configure(bg=original_bg))
    
    def update_history(self):
        """Обновление истории бросков"""
        self.history_text.configure(state='normal')
        self.history_text.delete(1.0, tk.END)
        
        # Показываем последние 10 бросков
        recent_rolls = self.results_history[-10:]
        for i, roll in enumerate(recent_rolls, 1):
            self.history_text.insert(tk.END, f"Бросок {len(self.results_history)-10+i}: {roll}\n")
        
        self.history_text.configure(state='disabled')
    
    def reset_stats(self):
        """Сброс статистики"""
        self.roll_count = 0
        self.results_history = []
        self.stats_label.configure(text="Бросков: 0")
        self.history_text.configure(state='normal')
        self.history_text.delete(1.0, tk.END)
        self.history_text.configure(state='disabled')
        self.result_label.configure(text="Нажмите 'Бросить кубик' чтобы начать")
        self.dice_label.configure(image=self.dice_images[0])

def main():
    root = tk.Tk()
    app = DiceGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()