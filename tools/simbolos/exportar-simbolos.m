#import <AppKit/AppKit.h>
#import <objc/message.h>
// uso: simbolos <pasta> <pontos> <regular|medium> <sufixo> <nomes...>
// Gera NOME.pdf vetorial (16 pt, regular, preto) a partir das camadas monocromáticas do glifo:
// camadas normais somadas, camadas borracha subtraídas, na ordem. Compara com o desenho do AppKit em 8x.
static CGMutablePathRef acc;
static void walk(id l){
  NSArray*sub=[l valueForKey:@"sublayers"];
  if(sub.count){ for(id s in sub) walk(s); return; }
  id ps=((id(*)(id,SEL,double))objc_msgSend)(l,NSSelectorFromString(@"pathAtScale:"),1.0);
  CGPathRef p=(__bridge CGPathRef)[ps valueForKey:@"path"]; if(!p) return;
  BOOL er=[[l valueForKey:@"isEraserLayer"] boolValue]; double op=[[l valueForKey:@"opacity"] doubleValue];
  if(er && op>=0.5) er=NO; // "borracha" com opacidade 1 desenha (como as linhas do globe); só a de opacidade 0 apaga
  CGPathRef r;
  if(!er && CGPathIsEmpty(acc)) r=CGPathCreateCopy(p); // primeira camada entra como está
  else r=er? CGPathCreateCopyBySubtractingPath(acc,p,false) : CGPathCreateCopyByUnioningPath(acc,p,false);
  CGPathRelease(acc); acc=CGPathCreateMutableCopy(r); CGPathRelease(r);
}
int main(int argc,char**argv){@autoreleasepool{
  NSString*out=@(argv[1]); int ok=0; NSMutableArray*falta=[NSMutableArray new];
  NSImageSymbolConfiguration*cfg=[NSImageSymbolConfiguration configurationWithPointSize:atof(argv[2]) weight:(strcmp(argv[3],"medium")?NSFontWeightRegular:NSFontWeightMedium)]; NSString*suf=@(argv[4]);
  for(int a=5;a<argc;a++){ NSString*n=@(argv[a]);
    NSImage*img=[[NSImage imageWithSystemSymbolName:n accessibilityDescription:nil] imageWithSymbolConfiguration:cfg];
    if(!img){[falta addObject:n];continue;}
    id g=[img.representations.firstObject valueForKey:@"vectorGlyph"];
    if(!g){[falta addObject:n];continue;}
    acc=CGPathCreateMutable();
    for(id l in [g valueForKey:@"monochromeLayers"]) walk(l);
    CGRect box=CGRectMake(0,0,img.size.width,img.size.height);
    int K=8, W=(int)ceil(box.size.width*K), H=(int)ceil(box.size.height*K);
    NSBitmapImageRep*bm=[[NSBitmapImageRep alloc] initWithBitmapDataPlanes:NULL pixelsWide:W pixelsHigh:H bitsPerSample:8 samplesPerPixel:4 hasAlpha:YES isPlanar:NO colorSpaceName:NSDeviceRGBColorSpace bytesPerRow:0 bitsPerPixel:0];
    bm.size=box.size;
    [NSGraphicsContext saveGraphicsState]; [NSGraphicsContext setCurrentContext:[NSGraphicsContext graphicsContextWithBitmapImageRep:bm]];
    [img drawInRect:box]; [NSGraphicsContext restoreGraphicsState];
    int x0=W,y0=H,x1=-1,y1=-1; unsigned char*px=bm.bitmapData; NSInteger bpr=bm.bytesPerRow;
    for(int y=0;y<H;y++)for(int x=0;x<W;x++) if(px[y*bpr+x*4+3]>127){ if(x<x0)x0=x; if(x>x1)x1=x; if(y<y0)y0=y; if(y>y1)y1=y; }
    CGRect ink=CGRectMake(x0/(double)K,(H-1-y1)/(double)K,(x1-x0+1)/(double)K,(y1-y0+1)/(double)K);
    CGRect pb=CGPathGetPathBoundingBox(acc);
    // AppKit às vezes desenha o glifo um pouco maior. Em símbolo achatado (minus, ellipsis), o lado curto é só a
    // espessura do traço e distorce a média: aí vale a escala do lado longo.
    double kx=ink.size.width/pb.size.width, ky=ink.size.height/pb.size.height;
    double k=pb.size.height<pb.size.width*0.25? kx : pb.size.width<pb.size.height*0.25? ky : (kx+ky)/2;
    CGAffineTransform tr=CGAffineTransformMake(k,0,0,-k,CGRectGetMidX(ink)-k*CGRectGetMidX(pb),CGRectGetMidY(ink)+k*CGRectGetMidY(pb));
    CGPathRef path=CGPathCreateCopyByTransformingPath(acc,&tr);
    NSBitmapImageRep*v=[[NSBitmapImageRep alloc] initWithBitmapDataPlanes:NULL pixelsWide:W pixelsHigh:H bitsPerSample:8 samplesPerPixel:4 hasAlpha:YES isPlanar:NO colorSpaceName:NSDeviceRGBColorSpace bytesPerRow:0 bitsPerPixel:0];
    CGContextRef vc=[NSGraphicsContext graphicsContextWithBitmapImageRep:v].CGContext;
    CGContextScaleCTM(vc,K,K); CGContextAddPath(vc,path); CGContextSetGrayFillColor(vc,0,1); CGContextFillPath(vc); CGContextFlush(vc);
    long diff=0,inkpx=0; unsigned char*q=v.bitmapData; NSInteger qb=v.bytesPerRow;
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){int A=px[y*bpr+x*4+3]>127,B=q[y*qb+x*4+3]>127; inkpx+=A; diff+=(A!=B);}
    printf("%-34s escala %.3f diff %.1f%%\n",[n UTF8String],k,100.0*diff/(inkpx?inkpx:1));
    CGContextRef c=CGPDFContextCreateWithURL((__bridge CFURLRef)[NSURL fileURLWithPath:[NSString stringWithFormat:@"%@/%@%@.pdf",out,n,suf]],&box,NULL);
    CGPDFContextBeginPage(c,NULL); CGContextAddPath(c,path); CGContextSetGrayFillColor(c,0,1); CGContextFillPath(c); CGPDFContextEndPage(c); CGPDFContextClose(c); CGContextRelease(c);
    CGPathRelease(path); CGPathRelease(acc); ok++;
  }
  printf("exportados: %d\nfaltaram: %s\n",ok,[[falta componentsJoinedByString:@", "] UTF8String]);
}}
