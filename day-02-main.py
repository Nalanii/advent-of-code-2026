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

def rearrange(program):
    programList = list(program)
    patternList = list(PATTERN)
    firstChar = patternList[0]
    patternList.remove(firstChar)
    patternList.reverse()
    sortingPattern = [firstChar] + patternList
    # current letter is always king
    # second best is the letter right behind it
    
    programList.sort(key=lambda x: sortingPattern.index(x))
    return ''.join(programList)

def tests():
    assert distanceBetweenTwoLettersInPattern('g', 'o') == 4
    assert distanceBetweenTwoLettersInPattern('y', 'g') == 1
    assert distanceBetweenTwoLettersInPattern('r', 'v') == 5
    assert distanceBetweenTwoLettersInPattern('v', 'b') == 5

    assert distanceBetweenTwoLettersInPattern('r', 'r') == 6
    assert distanceBetweenTwoLettersInPattern('o', 'o') == 6
    assert distanceBetweenTwoLettersInPattern('y', 'y') == 6
    assert distanceBetweenTwoLettersInPattern('g', 'g') == 6
    assert distanceBetweenTwoLettersInPattern('b', 'b') == 6
    assert distanceBetweenTwoLettersInPattern('v', 'v') == 6

    assert distanceCalculator('roygbv') == 11
    assert distanceCalculator('vbgyor') == 30
    assert distanceCalculator('vvvvvv') == 35

    rearrange1 = rearrange('rybryb')
    assert rearrange1 == 'rrbbyy'
    assert distanceCalculator(rearrange1) == 32

    rearrange2 = rearrange('vrvbvg')
    assert rearrange2 == 'rvvvbg'
    assert distanceCalculator(rearrange2) == 33

    assert distanceCalculator(rearrange('groovyyoyo')) == 55
    assert distanceCalculator(rearrange('roygbvroygbvroygbv')) == 103

program = ''

for line in fileinput.input(files='day-02-input.txt'):
    program = line.strip()
    break

distance = distanceCalculator(program)
print('original distance:', distance)

rearrangedDistance = distanceCalculator(rearrange(program))
print('rearranged distance:', rearrangedDistance)