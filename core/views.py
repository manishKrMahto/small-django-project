from django.shortcuts import HttpResponse
import random
import string

def home(request):
    return HttpResponse("i am home")

def high_memory_view(request):
    """
    This view intentionally consumes a large amount of memory
    by creating large in-memory data structures.
    Useful for testing memory profiling and optimization.
    """

    # Create a large list of random strings
    large_data = []
    for _ in range(500000):  # Increase/decrease for more/less memory usage
        rand_str = ''.join(random.choices(string.ascii_letters + string.digits, k=50))
        large_data.append(rand_str)

    # Create another large structure (dictionary)
    large_dict = {i: large_data[i] for i in range(len(large_data))}

    # Combine data into a response string (this also consumes memory)
    response_text = f"Generated {len(large_data)} records.\n"
    response_text += f"Dictionary size: {len(large_dict)}\n"
    response_text += f"Sample data: {large_data[:5]}"

    return HttpResponse(response_text)