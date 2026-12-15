grid = ['X','M','A','S','Q',
        'Q','M','Q','S','Q',
        'Q','Q','A','S','Q',
        'X','Q','Q','S','Q']

def count_xmas(grid):
    if not grid or not grid[0]:
        return 0
        
    rows = len(grid)
    cols = len(grid[0])
    target = "XMAS"
    count = 0
    
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1),   # Right
        (-1, -1), # Up-Left
        (-1, 1),  # Up-Right
        (1, -1),  # Down-Left
        (1, 1)    # Down-Right
    ]
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == target[0]:
                
                for dr, dc in directions:
                    found_match = True
                    
                    for i in range(1, len(target)):
                        nr = r + (dr * i)
                        nc = c + (dc * i)
                        
                        if (0 <= nr < rows and 0 <= nc < cols) and grid[nr][nc] == target[i]:
                            continue
                        else:
                            found_match = False
                            break
                            
                    if found_match:
                        count += 1
                        
    return count

# --- Test with your previous grid ---
sample_grid = [
    "MMMSXXMASM",
    "MSAMXMSMSA",
    "AMXSXMAAMM",
    "MSAMASMSMX",
    "XMASAMXAMM",
    "XXAMMXXAMA",
    "SMSMSASXSS",
    "SAXAMASAAA",
    "MAMMMXMMMM",
    "MXMXAXMASX"
]


total = count_xmas(sample_grid)
print(f"Total matches found: {total}") 
