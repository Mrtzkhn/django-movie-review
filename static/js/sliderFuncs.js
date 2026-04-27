function calculateConstrainedPosition(position, min, max) {
    return Math.min(Math.max(position, min), max);
}

function toFixedWithoutRounding(number, decimals) {
    const factor = Math.pow(10, decimals);
    const truncated = Math.trunc(number * factor) / factor;

    // Ensure the result has the required decimal places
    return truncated.toFixed(decimals);
}

function updatePointerPosition(leftPointer, rightPointer, interactionPosition, sliderMin, sliderMax, type) {
    let sliderBoundaryStart, sliderBoundaryEnd;
    let rightPointerPosition =sliderMax - Math.abs(parseFloat(window.getComputedStyle(rightPointer).transform.split(',')[4])) || sliderMin
    let leftPointerPosition = parseFloat(window.getComputedStyle(leftPointer).transform.split(',')[4]) || sliderMin

    // Set boundaryStart and boundaryEnd based on the type
    if (type === 'left') {
        sliderBoundaryStart = sliderMin;
        sliderBoundaryEnd = rightPointerPosition;

    } else if (type === 'right') {
        sliderBoundaryStart = leftPointerPosition;
        sliderBoundaryEnd = sliderMax;
    }

    // Ensure the interaction position is within slider boundaries
    const constrainedPosition = calculateConstrainedPosition(interactionPosition, sliderBoundaryStart, sliderBoundaryEnd);

    // Determine the translation distance relative to the pointer's initial position
    const translation = constrainedPosition - (type === 'left' ? sliderMin : sliderMax);

    // Update the pointer position using translateX
    if (type === 'left') {
        leftPointer.style.transform = `translateX(${translation}px) rotate(45deg)`;

        // Adjust z-index for dragging
        leftPointer.style.zIndex = '2';
        rightPointer.style.zIndex = '1';
    } else if (type === 'right') {
        rightPointer.style.transform = `translateX(${translation}px) rotate(45deg)`;

        // Adjust z-index for dragging
        rightPointer.style.zIndex = '2';
        leftPointer.style.zIndex = '1';
    }
}


function map(
    otherValueContainer, leftPointer, rightPointer, interactionPosition, originStart,
    originEnd, targetStart, targetEnd, type, precision)
{
    let sliderBoundaryStart, sliderBoundaryEnd;
    let rightPointerPosition = originEnd - Math.abs(parseFloat(window.getComputedStyle(rightPointer).transform.split(',')[4])) || originStart
    let leftPointerPosition = parseFloat(window.getComputedStyle(leftPointer).transform.split(',')[4]) || originStart

    // Set boundaryStart and boundaryEnd based on the type
    if (type === 'left') {
        sliderBoundaryStart = originStart;
        sliderBoundaryEnd = rightPointerPosition;

    } else if (type === 'right') {
        sliderBoundaryStart = leftPointerPosition;
        sliderBoundaryEnd = originEnd;
    }


    // Ensure the interaction position is within slider boundaries
    const constrainedPosition = calculateConstrainedPosition(interactionPosition, sliderBoundaryStart, sliderBoundaryEnd);

    // Normalize the constrained position to a 0-1 range based on the slider boundaries
    const normalized = (constrainedPosition - originStart) / (originEnd - originStart);

    // Scale the normalized value to the target range (value range)
    let mappedValue = targetStart + normalized * (targetEnd - targetStart);

    // Truncate the value to the specified precision without rounding
    mappedValue = toFixedWithoutRounding(mappedValue, precision);

    // Return the final mapped value
    return mappedValue;
}


function updateSliderValue(
    input, valueContainer, otherValueContainer, leftPointer, rightPointer,
    interactionPosition, sliderMin, sliderMax, valueStart, valueEnd, type, precision)
{
    let mappedValue = map(
        otherValueContainer, leftPointer, rightPointer, interactionPosition, sliderMin,
        sliderMax, valueStart, valueEnd, type, precision
    )

    valueContainer.textContent = mappedValue

    // update the input element
    input.value = mappedValue
}


function toggleTextSelection(disable) {
    document.body.style.userSelect = disable ? 'none' : 'auto';
}


function getPointerOffset(event, rect) {
    return event.clientX - rect.left;
}


function setupRangeSlider(
    startInput, endInput, leftPointer, rightPointer, rangeTrack, startValueContainer, endValueContainer,
    defaultValueStart, defaultValueEnd, isDraggingLeftPointer, isDraggingRightPointer, precision){

    // Make sure that the value in each value container is as the same as the value in
    // its corresponding inputs
    startValueContainer.textContent = startInput.value
    endValueContainer.textContent = endInput.value

    function startDragging(type) {
        if (type === 'left'){
            isDraggingLeftPointer = true
        }
        else if (type === 'right'){
            isDraggingRightPointer = true
        }
    }

    function stopDragging() {
        isDraggingLeftPointer = false
        isDraggingRightPointer = false
    }

    function calculateSliderBounds() {
        // Get the bounding rectangle of the range track (the slider track)
        const sliderRect = rangeTrack.getBoundingClientRect();

        // Define the minimum position for the slider (leftmost limit of the track).
        const sliderMin = 0;

        // Calculate the maximum position for the slider (rightmost limit of the track).
        const pointerWidth = parseFloat(window.getComputedStyle(rightPointer).width);
        const sliderMax = sliderRect.width - pointerWidth;

        return { sliderRect, sliderMin, sliderMax };
    }

    function handlePointerDrag(e) {
        const { sliderRect, sliderMin, sliderMax } = calculateSliderBounds();

        let interactionPosition;
        if (e.touches) {
            // Handle touch events
            interactionPosition = getPointerOffset(e.touches[0], sliderRect);
        } else {
            // Handle mouse events
            interactionPosition = getPointerOffset(e, sliderRect);
        }

        if (isDraggingLeftPointer) {
            toggleTextSelection(true); // Disable text selection

            updatePointerPosition(leftPointer, rightPointer, interactionPosition, sliderMin, sliderMax, 'left');
            updateSliderValue(startInput, startValueContainer, endValueContainer, leftPointer, rightPointer,
                interactionPosition, sliderMin, sliderMax, defaultValueStart, defaultValueEnd, 'left', precision);
        }
        else if (isDraggingRightPointer) {
            toggleTextSelection(true); // Disable text selection

            updatePointerPosition(leftPointer, rightPointer, interactionPosition, sliderMin, sliderMax, 'right');
            updateSliderValue(endInput, endValueContainer, startValueContainer, leftPointer, rightPointer,
                interactionPosition, sliderMin, sliderMax, defaultValueStart, defaultValueEnd, 'right', precision);
        }
    }

    function handleTrackClick(e) {
        const { sliderRect, sliderMin, sliderMax } = calculateSliderBounds();

        toggleTextSelection(true); // Disable text selection

        let interactionPosition;
        if (e.touches) {
            interactionPosition = getPointerOffset(e.touches[0], sliderRect);
        } else {
            interactionPosition = getPointerOffset(e, sliderRect);
        }

        const leftPointerPosition = parseFloat(window.getComputedStyle(leftPointer).transform.split(',')[4]) || sliderMin;
        const rightPointerPosition = sliderMax - Math.abs(parseFloat(window.getComputedStyle(rightPointer).transform.split(',')[4])) || sliderMin;
        const midPosition = (leftPointerPosition + rightPointerPosition) / 2

        if (interactionPosition < midPosition) {
            updatePointerPosition(leftPointer, rightPointer, interactionPosition, sliderMin, sliderMax, 'left');
            updateSliderValue(startInput, startValueContainer, endValueContainer, leftPointer, rightPointer,
                interactionPosition, sliderMin, sliderMax, defaultValueStart, defaultValueEnd, 'left', precision);
        }
        else if (interactionPosition > midPosition) {
            updatePointerPosition(leftPointer, rightPointer, interactionPosition, sliderMin, sliderMax, 'right');
            updateSliderValue(endInput, endValueContainer, startValueContainer, leftPointer, rightPointer,
                interactionPosition, sliderMin, sliderMax, defaultValueStart, defaultValueEnd, 'right', precision);
        }
    }

    // Mouse Event for pointers
    leftPointer.addEventListener('mousedown', () => {startDragging('left')});
    rightPointer.addEventListener('mousedown', () => {startDragging('right')});
    document.addEventListener('mousemove', handlePointerDrag);

    // Touch Event for pointers
    leftPointer.addEventListener('touchstart', () => {startDragging('left')});
    rightPointer.addEventListener('touchstart', () => {startDragging('right')});
    document.addEventListener('touchmove', handlePointerDrag);

    // Mouse Event for rangeTrack
    rangeTrack.addEventListener('mousedown', handleTrackClick);

    // Touch Event for rangeTrack
    rangeTrack.addEventListener('touchstart', handleTrackClick);

    // Terminating
    document.addEventListener('mouseup', () => {
        stopDragging()
        toggleTextSelection(false)
    });
    document.addEventListener('touchend', () => {
        stopDragging()
        toggleTextSelection(false)
    });

}

