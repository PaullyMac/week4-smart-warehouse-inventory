<?php
namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;

class RfidController extends Controller
{
    public function scan(Request $request)
{
    $payload = [
        'sku'      => $request->input('sku'),
        'status'   => $request->input('status', 'IN'),
        'quantity' => $request->input('quantity', 1),
    ];

    \Log::debug('Outgoing payload', $payload);

    $response = Http::post('http://localhost:5001/rfid-scan', $payload);

    \Log::debug('Upstream status '.$response->status(), ['body' => $response->body()]);

    return $response->successful()
        ? response()->json(['ok' => true], 201)
        : response()->json(['error' => $response->body()], 500);
}

}
