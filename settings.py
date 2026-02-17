class Settings:
   """A class to store all settings of Alien Invasion!"""
   
   def __init__(self):
      """Initialize the game settings"""
      #screen settings
      self.screen_width = 1200
      self.screen_height = 800
      self.big_color =(0,0,255)
      self.ship_speed = 2.5
      
      #Bullets settings
      self.bullet_width =25
      self.bullet_height =15
      self.bullet_speed = 3
      self.bullet_color = (60,60,60)
      self.bullets_allowed = 60
      
      #alien settings
      self.alien_speed = 1.0
      self.fleet_drop_speed = 10
      #Fleet direction 1 represents 1 right; -1 represents left: 
      self.fleet_direction = 1
      
      #ship settings
      self.ship_speed = 1.5
      self.ship_limit = 3
      
      #How quickly the game speeds up
      self.speedup_scale = 1.1

      #How quickly the alien point values increase
      self.score_scale = 1.5
      self.initialize_dynamic_settings()

   def initialize_dynamic_settings(self):
       """Initialize settings that change throughout the game"""
       self.ship_speed = 1.5
       self.bullet_speed = 3
       self.alien_speed = 1.0

       #fleet_direction of 1 represents right; -1 represents left.
       self.fleet_direction = 1
       #Scoring
       self.aliens_points = 50

   def increase_speed(self):
       """Increase speed settings and alien point values"""
       self.ship_speed *= self.speedup_scale
       self.bullet_speed *= self.speedup_scale
       self.alien_speed *= self.speedup_scale
       self.aliens_points = int (self.aliens_points * self.score_scale)
       #print(self.aliens_points)
