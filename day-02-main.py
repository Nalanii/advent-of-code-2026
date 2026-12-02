import fileinput
PATTERN = 'roygbv'

def isValidPos(pos, patternLen):
    return isinstance(pos, int) and pos < patternLen and pos >= 0
    

def distanceBetweenTwoLettersInPattern(startLetter, endLetter):
    startPos = PATTERN.find(startLetter)
    endPos = PATTERN.find(endLetter)

    patternLen = len(PATTERN)

    if not isValidPos(startPos, patternLen) or not isValidPos(endPos, patternLen):
        raise Exception('Something has gone terribly wrong')

    if startPos < endPos:
        return endPos - startPos
    else:
        return patternLen - startPos + endPos

def distanceCalculator(program):
    totalDistance = 0
    patternInd = 0

    for waypoint in program:
        currentPatternLetter = PATTERN[patternInd]
        distance = distanceBetweenTwoLettersInPattern(currentPatternLetter, waypoint)
        totalDistance += distance
        patternInd = (patternInd + distance) % len(PATTERN)
        
    return totalDistance

def tests():
    assert distanceBetweenTwoLettersInPattern('g', 'o') == 4
    assert distanceBetweenTwoLettersInPattern('y', 'g') == 1
    assert distanceBetweenTwoLettersInPattern('r', 'v') == 5
    assert distanceBetweenTwoLettersInPattern('r', 'r') == 6
    assert distanceBetweenTwoLettersInPattern('v', 'v') == 6
    assert distanceBetweenTwoLettersInPattern('y', 'y') == 6

    assert distanceCalculator('roygbv') == 11
    assert distanceCalculator('vbgyor') == 30
    assert distanceCalculator('vvvvvv') == 35

program = ''

for line in fileinput.input(files='day-02-input.txt'):
    program = line.strip()
    break

distance = distanceCalculator(program)
print(distance)