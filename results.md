# Lab DA-1 Results

## Objective
Implement an RPC framework with support for object marshalling and type validation.

## Implementation
- Implemented StudentProfile object
- Added calculate_grade_average RPC method
- Implemented validate_types() in marshalling layer

## Validation
The server raises a TypeError if:
- id is not an integer
- grades contain non-integer values

## Result
RPC calls succeed with valid data and fail safely with incorrect types.
