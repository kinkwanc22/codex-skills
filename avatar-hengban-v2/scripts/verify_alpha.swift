import AVFoundation
let asset=AVURLAsset(url:URL(fileURLWithPath:CommandLine.arguments[1]))
let track=asset.tracks(withMediaType:.video)[0]
precondition(track.hasMediaCharacteristic(.containsAlphaChannel))
let r=try AVAssetReader(asset:asset)
let out=AVAssetReaderTrackOutput(track:track,outputSettings:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA])
r.add(out)
precondition(r.startReading())
var count=0, minA=255, maxA=0
while let sample=out.copyNextSampleBuffer(){
 if count%60==0 {
 let b=CMSampleBufferGetImageBuffer(sample)!
 CVPixelBufferLockBaseAddress(b,.readOnly)
 let bytes=CVPixelBufferGetBaseAddress(b)!.assumingMemoryBound(to:UInt8.self)
 for y in stride(from:0,to:CVPixelBufferGetHeight(b),by:3) {
 let row=y*CVPixelBufferGetBytesPerRow(b)
 for x in stride(from:0,to:CVPixelBufferGetWidth(b),by:3){
 let a=Int(bytes[row+x*4+3]);minA=min(minA,a);maxA=max(maxA,a)
 }}
 CVPixelBufferUnlockBaseAddress(b,.readOnly)
 }
 count+=1
}
precondition(r.status == .completed && minA<10 && maxA>100 && count==Int(CommandLine.arguments[2])!)
print(count,minA,maxA)
