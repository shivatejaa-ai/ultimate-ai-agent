from memory import init_db, save_memory, get_memories

# Create the database and table
init_db()

# Save a sample memory
save_memory("user1", "Favorite language is Python")

# Retrieve memories
memories = get_memories("user1")

# Print them
print(memories)