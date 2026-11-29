# CP1404 Assignment 2 - Song Supply 2.0 by Mobin Biju

A Python project with GUI and Console programs that (re)use classes to manage a list of songs to learn.

# Project Reflection

## 1. How long did the entire project (assignment 2) take you?
 
28 hours

## 2. What are you most satisfied with?

I’m most satisfied with how I applied the CP1404 programming patterns to organise my code. I used the Song class to represent one song and SongCollection to manage the list. Both the console program and the Kivy app use these classes, so I could reuse the same code for managing songs in both versions.

## 3. What are you least satisfied with?

I’m least satisfied with how late I started. I would have liked more time to sketch out each function on paper and think through how the classes and the GUI would work together before I started coding.

## 4. What worked well in your development process?

Testing Song and SongCollection separately from the GUI worked well.

## 5. What about your process could be improved the next time you do a project like this?

Next time, I would start earlier and break the work into smaller stages. I would sketch what each function needs to do, implement and test the classes, then connect one GUI feature at a time. I would also leave time at the end to check the whole program, including invalid input and whether changes are saved when the app closes.

## 6. Describe what learning resources you used and how you used them.

I used my Assignment 1 console program as a reference when adapting it to use Song and SongCollection. I also used the test scripts to check what the classes should do. For example, the SongCollection tests showed me how to check that saving and reloading the songs preserved their learned status.

## 7. Describe the main challenges or obstacles you faced and how you overcame them.

One challenge was keeping the GUI up to date when a song’s learned status changed. I linked each button to its Song object so clicking it would update the correct song. After changing the status, I refreshed the button’s text and colour and recalculated the song counts. This made sure the button and the totals showed the same change.
