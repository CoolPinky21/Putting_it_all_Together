def load_data(fn: str) -> dict:
    myFile = open(fn, "r")
    line = myFile.readline()
    line = line.replace("\n", "")
    dictionary = {}
    dictionary["name"] = str(line)
    line = myFile.readline()
    line = line.replace("\n", "")
    boardExit = line.split(",") #size of board and the number of exits
    dictionary["size"] = int(boardExit[0])
    line = myFile.readline()
    line = line.replace("\n", "")
    startCord = line.split(",")
    for a in range(len(startCord)):
        startCord[a] = int(startCord[a])
    dictionary["start"] = startCord
    line = myFile.readline()
    exitsList = []
    for i in range(int(boardExit[1])):
        line = line.replace("\n", "")
        exitCord = line.split(",")
        for a in range(len(exitCord)):
            exitCord[a] = int(exitCord[a])
        exitsList += [exitCord]
        line = myFile.readline()
    dictionary["exits"] = exitsList
    boardList = []
    while line != "":
        line = line.replace("\n", "")
        boardLine = line.split(",")

        for i in range(len(boardLine)):
            boardLine[i] = int(boardLine[i])
        boardList += [boardLine]
        line = myFile.readline()
    dictionary["board"] = boardList
    dictionary["steps"] = list([])
    dictionary["locations"] = startCord
    dictionary["path"] = list([])
    myFile = myFile.close()
    return dictionary

def save_data(fn: str, data: dict) -> None:
    myFile = open(fn, "w")
    myFile.write("Name: " + data.get("name") + "\n")
    myFile.write("Size: " + str(data.get("size")) + "\n")
    myFile.write("Start: " + str(data.get("start")) + "\n")
    if len(data.get("steps")) == 0:
        myFile.write("Steps: " + "0" + "\n")
    else:
        stepList = data.get("steps")
        stepList = change(stepList)
        myFile.write("Steps: " + str(len(stepList)) + "\n")
        for i in range(len(stepList)):
            myFile.write(stepList[i] + "\n")
    myFile = myFile.close()

#point ex: [0,2] 0 = row, 2 = col
# row = y col = x
def can_move(data: dict, col: int, row: int) -> bool:
    boardList = data.get("board")
    if ( (not (0 <= row and row < len(boardList))) or ( not( 0<= col and col < len(boardList)))) or (boardList[row][col] == 1):
            return False
    return True

def isExit(data: dict, row: int, col: int) -> bool:
    exitList = data.get("exits")
    for i in range(len(exitList)):
         if exitList[i][1] == row and exitList[i][0] == col:
              return True
    return False

     
def solve_helper(data: dict, col: int, row: int) -> None:
    path = data.get("path", [])
    boardList = data.get("board")
    boardList[row][col] = 1
    data["board"] = boardList
    #for i in range(4):
    exitCheck = isExit(data, row, col)
    if exitCheck == True:
        stepsList = list(data.get("path"))
        totalStep = list(data.get("steps"))
        
        if len(totalStep) != 0: 
            if len(stepsList) < len(totalStep):
                data["steps"] = stepsList
        else:
            data["steps"] = stepsList
            return
    #location = data.get("locations")
    #row = location[0]
    #col = location[1]
    #---------------------------------
    
    for i in range(4):
        if i == 0:
            direction = "R"
            newrow = row
            newcol = col + 1
        if i == 1:
            direction = "U"
            newrow = row - 1
            newcol = col
        if i == 2:
            direction = "D"
            newrow = row + 1
            newcol = col
        if i == 3:
            direction = "L"
            newrow = row
            newcol = col - 1
        if can_move(data, newcol, newrow):
            newpath = path + [direction]
            data["path"] = newpath
            solve_helper(data, newcol, newrow)
    boardList = data.get("board")
    boardList[row][col] = 0
    data["board"] = boardList
def change(lst):
    for i in range(len(lst)):
        if lst[i] == "R":
            lst[i] = "RIGHT"
        if lst[i] == "L":
            lst[i] = "LEFT"
        if lst[i] == "U":
            lst[i] = "UP"
        if lst[i] == "D":
            lst[i] = "DOWN"
    return lst
def solve(input_fn: str, output_fn: str) -> None:
    data = load_data(input_fn)
    boardList = data.get("board")
    if len(boardList) == 0:
        save_data(output_fn, data)
        return
    startList = data.get("start")
    row = startList[1]
    col = startList[0]
    solve_helper(data, col, row)
    save_data(output_fn, data)
    

def main():
    solve("Maze/rand_5x5_sm_no0.csv", "Maze/file.txt")
    pass


if __name__ == "__main__":
    main()



